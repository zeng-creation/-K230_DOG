"""Back up, upload, compile and read back scripts over the K230 USB REPL."""
import base64
import hashlib
from pathlib import Path
import re
import serial
import time
import argparse

ROOT=Path(__file__).resolve().parent
NAMES=('robot_page.py','robot_web.py','robot_tuning.py','robot_wifi_bridge.py','robot_i2c.py','robot_dog.py','robot_config.py','K230_person_i2c.py','main.py')

def prompt(port,timeout=10):
    end=time.monotonic()+timeout
    data=bytearray()
    while time.monotonic()<end:
        data.extend(port.read(4096))
        if data.endswith(b'>>> '):return bytes(data)
    raise TimeoutError(repr(data[-600:]))

def interrupt(port,timeout=20):
    """Reach a REPL even if the first Ctrl-C arrives during automatic boot."""
    end=time.monotonic()+timeout
    retry=0
    data=bytearray()
    while time.monotonic()<end:
        now=time.monotonic()
        if now>=retry:
            # A second immediate Ctrl-C can interrupt camera cleanup itself.
            # Allow the sensor/media finally blocks time to release resources.
            port.write(b'\x03\x02\r')
            retry=now+3
        data.extend(port.read(4096))
        if data.endswith(b'>>> '):return bytes(data)
    raise TimeoutError(repr(data[-600:]))

def command(port,text):
    port.write(text.encode('ascii')+b'\r')
    data=prompt(port)
    # Printed source can legitimately contain "except OSError:". Match
    # actual REPL exception lines, rather than substrings in normal output.
    if re.search(rb'(?:^|[\r\n])Traceback \(most recent call last\):',data) or \
       re.search(rb'(?:^|[\r\n])(?:[A-Za-z_]\w*Error|Exception|KeyboardInterrupt):',data):
        raise RuntimeError(repr(data))
    return data

def download(port,path):
    command(port,"f=open(%r,'rb')"%path)
    result=bytearray()
    try:
        while True:
            data=command(port,"print('DATA'+ubinascii.b2a_base64(f.read(384)).decode().strip())")
            match=re.search(rb'(?:\r|\n)DATA([A-Za-z0-9+/=]*)(?:\r|\n)',data)
            if match is None:raise RuntimeError(repr(data))
            chunk=base64.b64decode(match[1])
            if not chunk:break
            result.extend(chunk)
    finally:command(port,'f.close()')
    return bytes(result)

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--port',default='COM9')
    parser.add_argument('--baud',type=int,default=12000000)
    parser.add_argument('--files',nargs='+',choices=NAMES,default=NAMES)
    args=parser.parse_args()
    backup=ROOT/'tmp'/'backups'/('k230_'+time.strftime('%Y%m%d_%H%M%S'))
    backup.mkdir(parents=True,exist_ok=True)
    with serial.Serial(args.port,args.baud,timeout=.1,write_timeout=2) as port:
        interrupt(port)
        command(port,'import os,ubinascii,gc')
        listing=command(port,"print(os.listdir('/sdcard'))")
        for name in args.files:
            path='/sdcard/'+name
            if ("'"+name+"'").encode() in listing:
                (backup/name).write_bytes(download(port,path))
            data=(ROOT/name).read_bytes()
            temp=path+'.uploading'
            command(port,"f=open(%r,'wb')"%temp)
            for offset in range(0,len(data),96):
                command(port,"f.write(ubinascii.a2b_base64('%s'))"%base64.b64encode(data[offset:offset+96]).decode())
            command(port,'f.close()')
            command(port,"f=open(%r); compile(f.read(),%r,'exec'); f.close()"%(temp,temp))
            verified=download(port,temp)
            if verified!=data:raise RuntimeError('Readback mismatch: '+name)
            command(port,'gc.collect()')
            if ("'"+name+"'").encode() in listing:
                command(port,"os.rename(%r,%r)"%(path,path+'.before_20261201_'+str(int(time.time()))))
            command(port,"os.rename(%r,%r)"%(temp,path))
            print('VERIFIED',name,len(data),hashlib.sha256(data).hexdigest()[:16],flush=True)
        command(port,"os.sync() if hasattr(os,'sync') else None")
        port.write(b'\x04')
        end=time.monotonic()+14
        log=bytearray()
        while time.monotonic()<end:log.extend(port.read(4096))
        (ROOT/'tmp'/'k230_integration_startup.log').write_bytes(log)
        print(log.decode('utf8','replace')[-7000:])

if __name__=='__main__':main()
