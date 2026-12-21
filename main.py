"""Standalone startup supervisor; record failures and retry after a cold boot."""
import os
import sys
import time
import gc

if '/sdcard' not in sys.path:
    sys.path.insert(0,'/sdcard')

def record(message, error=None):
    print(message)
    try:
        path='/sdcard/robot_startup.log'
        try:
            if os.stat(path)[6]>32768:
                try:os.remove(path+'.previous')
                except OSError:pass
                os.rename(path,path+'.previous')
        except OSError:pass
        with open(path,'a') as log:
            log.write('%s %s\n'%(time.ticks_ms(),message))
            if error is not None:sys.print_exception(error,log)
        if hasattr(os,'sync'):os.sync()
    except Exception as log_error:
        print('Startup log unavailable:',log_error)

def startup():
    record('ROBOT POWER-ON')
    # Let USB enumerate before camera/model setup; Ctrl-C can stop this wait.
    try:os.exitpoint(os.EXITPOINT_ENABLE)
    except AttributeError:pass
    for seconds in range(5,0,-1):
        print('ROBOT starts in',seconds,'seconds')
        if hasattr(os,'exitpoint'):os.exitpoint()
        time.sleep_ms(1000)
    attempt=0
    while True:
        attempt+=1
        try:
            record('ROBOT START attempt=%d'%attempt)
            from robot_dog import main
            main()
            record('ROBOT application returned; restarting')
        except KeyboardInterrupt:
            # Keep USB Ctrl-C available for development and file deployment.
            raise
        except Exception as error:
            record('ROBOT startup/runtime failure; retry in 3 seconds',error)
            sys.print_exception(error)
        gc.collect()
        time.sleep_ms(3000)

if __name__=='__main__':
    startup()
