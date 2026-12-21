"""Persistent action pulse settings; MSP remains the PWM/motion controller."""
import json,os,time

# Order is shared with robot_control.c, for MCU mask and FNV-1a verification.
ACTIONS=(('STAND',0x25,True),('GO',0x19,False),('BACK',0x20,False),
         ('LEFT',0x11,False),('RIGHT',0x12,False),('FAST',0x26,False),
         ('SWING',0x21,False),('SIT',0x23,True),('GETDOWN',0x22,True),
         ('SLEEP',0x24,True),('SCRATCH',0x28,False))
LEG_NAMES=('MOT1 前右','MOT2 后右','MOT3 前左','MOT4 后左')

def action_info(name):
    for item in ACTIONS:
        if item[0]==name:return item
    raise ValueError('Unknown action')

def defaults(name):
    _,_,fixed=action_info(name)
    center={'STAND':[1500]*4,'SIT':[1500,2222,1500,778],
            'GETDOWN':[2500,2500,500,500],'SLEEP':[1800,1800,1200,1200]}.get(name)
    if fixed:return [[v,v,v] for v in center]
    return [[1000,1500,2000] for _ in range(4)]

def validate(name,values):
    _,_,fixed=action_info(name)
    if not isinstance(values,list) or len(values)!=4:raise ValueError('Need four legs')
    result=[]
    for row in values:
        if not isinstance(row,list) or len(row)!=3:raise ValueError('Need low/center/high')
        if any(type(v)!=int or v<500 or v>2500 for v in row):
            raise ValueError('Pulse must be an integer from 500 to 2500 us')
        if row[0]>row[1] or row[1]>row[2]:raise ValueError('Require low <= center <= high')
        if fixed and (row[0]!=row[1] or row[1]!=row[2]):
            raise ValueError('A pose needs one target per leg')
        result.append(row[:])
    return result

def config_hash(profiles):
    value=2166136261
    def add(b):return ((value^b)*16777619)&0xffffffff
    mask=0
    for index,(name,_,_) in enumerate(ACTIONS):
        enabled=name in profiles
        if enabled:mask|=1<<index
        value=add(1 if enabled else 0)
        if enabled:
            for row in profiles[name]:
                for pulse in row:
                    value=add(pulse&255);value=add(pulse>>8)
    return mask,value

def tuning_packet(operation,action,sequence,values=None):
    p=bytearray(29);p[0]=0xa7;p[1]=operation;p[2]=action;p[3]=sequence
    if values:
        for i,v in enumerate(values):p[4+i*2]=v&255;p[5+i*2]=v>>8
    for b in p[:-1]:p[-1]^=b
    return p

class RobotTuning:
    def __init__(self,get_bus,send_command,path='/sdcard/robot_motion.json'):
        self.get_bus=get_bus;self.command=send_command;self.path=path
        self.sequence=0;self.last_poll=None;self.ok=False;self.error=''
        self.profiles={};self.saved={};self.load_error=''
        self.load()

    def load(self):
        for path in (self.path,self.path+'.bak'):
            try:
                with open(path) as f:data=json.load(f)
            except OSError:continue
            except (ValueError,TypeError):
                self.load_error='Invalid saved settings';continue
            try:
                if data.get('version')!=1 or type(data.get('profiles'))!=dict:
                    raise ValueError('Invalid settings format')
                profiles={k:validate(k,v) for k,v in data['profiles'].items()}
            except (ValueError,TypeError,AttributeError):
                self.load_error='Invalid saved settings';continue
            self.saved=profiles;self.profiles={k:[r[:] for r in v] for k,v in profiles.items()}
            if path!=self.path:self.load_error='Recovered backup settings'
            return

    def write_file(self,profiles):
        temp=self.path+'.tmp';backup=self.path+'.bak'
        with open(temp,'w') as f:json.dump({'version':1,'profiles':profiles},f)
        if hasattr(os,'sync'):os.sync()
        try:os.remove(backup)
        except OSError:pass
        try:os.rename(self.path,backup)
        except OSError:
            # Only ignore a missing original; other errors must not lose it.
            try:
                with open(self.path):pass
            except OSError:pass
            else:raise
        os.rename(temp,self.path)
        if hasattr(os,'sync'):os.sync()

    def bus(self):
        b=self.get_bus()
        if b is None:raise OSError('MSP I2C unavailable')
        return b

    def query(self,code,length,header):
        b=self.bus();b.writeto(0x10,bytes((0xc3,code,0xc3^code)))
        # One OLED page can occupy the MCU for ~23 ms; allow it to service
        # the queued query before starting the controller read transaction.
        time.sleep_ms(30)
        p=b.readfrom(0x10,length);check=0
        for v in p:check^=v
        if len(p)!=length or p[0]!=header or p[1]!=1 or check:
            raise ValueError('MSP tuning reply invalid')
        return p

    def info(self):
        p=self.query(0x46,16,0xd4)
        return {'mask':p[2]|p[3]<<8,'hash':p[4]|p[5]<<8|p[6]<<16|p[7]<<24,
                'sequence':p[8],'operation':p[9],'result':p[10],
                'preview_leg':p[11],'preview_us':p[12]|p[13]<<8}

    def send(self,operation,action=0,values=None):
        self.sequence=(self.sequence+1)&255
        packet=tuning_packet(operation,action,self.sequence,values)
        # Retry idempotent updates with the same sequence on a transient bus error.
        error=None
        for _ in range(4):
            try:
                self.bus().writeto(0x10,packet)
                reply=self.info()
                if reply['sequence']!=self.sequence or reply['operation']!=operation:
                    raise ValueError('MSP did not acknowledge this update')
                if reply['result']:raise ValueError('MSP rejected settings')
                return reply
            except (OSError,ValueError) as e:error=e;time.sleep_ms(30)
        raise error

    def verify(self):
        reply=self.info();mask,digest=config_hash(self.profiles)
        if reply['mask']!=mask or reply['hash']!=digest:
            self.ok=False;raise ValueError('MSP settings do not match')
        self.ok=True;self.error='';return reply

    def synchronize(self):
        self.send(0)
        for name,code,_ in ACTIONS:
            if name in self.profiles:
                self.send(1,code,[v for row in self.profiles[name] for v in row])
        self.verify()

    def poll(self,status):
        now=time.ticks_ms()
        if self.last_poll is not None and time.ticks_diff(now,self.last_poll)<2000:return
        self.last_poll=now
        try:
            try:self.verify()
            except ValueError:self.synchronize()
            p=self.query(0x45,32,0xd3)
            status['leg_us']=[p[12+i*2]|p[13+i*2]<<8 for i in range(4)]
            status['mcu_ms']=p[8]|p[9]<<8|p[10]<<16|p[11]<<24
            status['motion_stage']=p[30]
        except (OSError,ValueError) as e:self.ok=False;self.error=str(e)
        status['tuning_ok']=self.ok;status['tuning_error']=self.error

    def state(self):
        return {'ok':True,'profiles':self.profiles,'saved':self.saved,
                'defaults':{name:defaults(name) for name,_,_ in ACTIONS},
                'actions':[{'name':n,'code':c,'fixed':f} for n,c,f in ACTIONS],
                'msp_verified':self.ok,'error':self.error,'load_error':self.load_error}

    def handle(self,operation,data):
        if type(data)!=dict:raise ValueError('Expected an object')
        if operation=='exit':
            self.command(0x10);return self.state()
        if operation=='preview':
            leg=data.get('leg');pulse=data.get('pulse')
            if type(leg)!=int or leg<1 or leg>4 or type(pulse)!=int or not 500<=pulse<=2500:
                raise ValueError('Invalid leg or pulse')
            self.command(0x10)
            self.send(3,leg,[pulse]);return self.state()
        name=data.get('action');_,code,_=action_info(name)
        if operation not in ('apply','save','reset','run'):raise ValueError('Unknown tuning operation')
        values=None if operation=='reset' else validate(name,data.get('values'))
        self.command(0x10)
        if operation=='reset':
            self.send(2,code);self.profiles.pop(name,None)
        else:
            self.send(1,code,[v for row in values for v in row]);self.profiles[name]=values
        self.verify()
        if operation in ('save','reset'):
            saved=dict(self.saved)
            if operation=='reset':saved.pop(name,None)
            else:saved[name]=values
            self.write_file(saved);self.saved=saved
        if operation=='run':self.command(code)
        return self.state()
