"""Pause camera/I2C for MSP flashing, then restart the saved K230 app."""
from pathlib import Path
import argparse,serial,subprocess,time
from deploy_k230 import interrupt,command

root=Path(__file__).resolve().parent
stamp=time.strftime('%Y%m%d_%H%M%S')
parser=argparse.ArgumentParser()
parser.add_argument('--attempts',type=int,choices=(1,2),default=1)
args=parser.parse_args()
def bounded_dss(script,timeout,label):
    # On Windows killing only dss.bat leaves Java holding stdout and the probe.
    # Write to a file and terminate only this invocation's process tree on timeout.
    path=root/'tmp'/('flash_'+stamp+'_'+label+'.log')
    with path.open('w',encoding='utf8') as log:
        process=subprocess.Popen(['D:/TOOl/CCS/ccs/ccs_base/scripting/bin/dss.bat',script],
                                 cwd=root,stdout=log,stderr=subprocess.STDOUT)
        try:
            process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            subprocess.run(['taskkill','/PID',str(process.pid),'/T','/F'],capture_output=True,timeout=10)
            process.wait(timeout=10)
            log.write('\nDSS_TIMEOUT: '+script+'\n')
    return path.read_text(encoding='utf8',errors='replace')

ready=False
result=None
with serial.Serial('COM9',12000000,timeout=.1,write_timeout=2) as port:
    try:
        interrupt(port);ready=True
        command(port,"from machine import FPIOA,Pin; f=FPIOA(); f.set_function(48,FPIOA.GPIO48,pu=1); f.set_function(49,FPIOA.GPIO49,pu=1); scl=Pin(48,Pin.IN,pull=Pin.PULL_UP); sda=Pin(49,Pin.IN,pull=Pin.PULL_UP)")
        reports=[]
        for attempt in range(args.attempts):
            output=bounded_dss('flash_robot.js',60,'attempt'+str(attempt+1))
            reports.append(output)
            print(output if len(output)<=10000 else output[:4500]+'\n[Full DSS log saved]\n'+output[-4500:],flush=True)
            if 'MAIN_FLASH_PROGRAMMED_NONMAIN_UNCHANGED' in output and 'SU03T_IBRD=17' in output and 'SU03T_FBRD=23' in output:break
            if attempt+1<args.attempts:
                reports.append(bounded_dss('tmp/reset_probe_only.js',20,'reset'))
        text='\n'.join(reports)
        (root/'tmp'/('flash_'+stamp+'_combined.log')).write_text(text,encoding='utf8')
        if 'MAIN_FLASH_PROGRAMMED_NONMAIN_UNCHANGED' not in output or 'SU03T_IBRD=17' not in output or 'SU03T_FBRD=23' not in output:
            raise RuntimeError('MSP flash/115200 readback was not verified')
    finally:
        if ready:
            port.write(b'\x04')
            data=bytearray();end=time.monotonic()+20
            while time.monotonic()<end:data.extend(port.read(4096))
            (root/'tmp'/('k230_after_flash_'+stamp+'.log')).write_bytes(data)
            print(data.decode(errors='replace')[-2600:],flush=True)
