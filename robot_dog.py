"""K230 standalone detector + Wi-Fi preview + I2C robot controls.

Run this on CanMV, not the Windows Python interpreter. The original detector
module remains usable on its own. Hardware startup may occur in either order.
"""
import sys
if "/sdcard" not in sys.path:
    sys.path.insert(0, "/sdcard")
import os, time, gc
import robot_config as cfg
from robot_web import RobotWeb, wifi_start,join_station
from robot_wifi_bridge import RobotWifiBridge
from robot_i2c import open_bus
from robot_tuning import RobotTuning
from media.sensor import Sensor
from machine import WDT
from K230_person_i2c import (PersonDetectionApp, PipeLine, FPIOA, I2C,
    RGB888P_SIZE, DISPLAY_SIZE, DISPLAY_MODE, KMODEL_PATH, MODEL_INPUT_SIZE,
    LABELS, ANCHORS, CONFIDENCE_THRESHOLD, NMS_THRESHOLD)

def person_state(detections, width, height):
    # Stateless fallback: choose the highest-confidence target.
    best = None
    for det in detections:
        if best is None or det[1] > best[1]:
            best = det
    if best is None:
        return (0, 50, 0, 0)
    percent = lambda x: int(max(0, min(100, x)))
    return (1, percent((float(best[2])+float(best[4]))*50/width),
            percent(float(best[1])*100), percent((float(best[5])-float(best[3]))*100/height))

class TargetTracker:
    def __init__(self):
        self.last_x = None
        self.last_seen = 0

    def update(self, detections, width, height, now):
        # Keep the same person through brief occlusions and confidence changes.
        # A target must reappear within 25% of its previous image position.
        locked = self.last_x is not None and time.ticks_diff(now, self.last_seen) < 700
        if locked:
            nearby = []
            for det in detections:
                state = person_state((det,), width, height)
                if abs(state[1] - self.last_x) <= 25:
                    nearby.append((abs(state[1] - self.last_x), -state[2], state))
            if not nearby:
                return (0, 50, 0, 0)
            state = min(nearby)[2]
        else:
            state = person_state(detections, width, height)
        if state[0]:
            self.last_x = state[1]
            self.last_seen = now
        return state

def vision_packet(state, sequence, version=2):
    if version == 2:
        p = bytearray((0xA6, state[0], state[1], state[2], state[3], sequence&255, 0))
    else:
        p = bytearray((0xA5, state[0], state[1], state[2], 0))
    for b in p[:-1]:
        p[-1] ^= b
    return p

def decode_telemetry(p):
    if len(p)!=16 or p[0]!=0xD2:
        raise ValueError("MSP telemetry header")
    check=0
    for b in p:check^=b
    if check:raise ValueError("MSP telemetry checksum")
    temperature=p[7]|p[8]<<8
    if temperature&0x8000:temperature-=65536
    return {"armed":bool(p[1]&1),"following":bool(p[1]&2),
            "environment_valid":bool(p[1]&4),"pan_enabled":bool(p[1]&8),
            "action":p[2],"last_command":p[3],"command_result":p[4],
            "pan_us":p[5]|p[6]<<8,"temperature":temperature/10,
            "humidity":(p[9]|p[10]<<8)/10,"voice_commands":p[11],
            "wifi_state":p[12],"msp_frames":p[13],"bad_frames":p[14]}

class PreviewSensor:
    """Configure the unused camera channel just before PipeLine starts it."""
    def __init__(self):
        self.camera = Sensor(fps=30)

    def __getattr__(self, name):
        return getattr(self.camera, name)

    def run(self):
        self.camera.set_framesize(w=cfg.PREVIEW_WIDTH,
                                  h=cfg.PREVIEW_HEIGHT, chn=1)
        self.camera.set_pixformat(Sensor.RGB565, chn=1)
        self.camera.run()

def main():
    watchdog=WDT(1,cfg.WATCHDOG_SECONDS)
    try:
        run(watchdog)
    finally:
        # This also covers Ctrl-C during bus/pipe setup before run's resource
        # cleanup exists, so the watchdog never remains owned by a traceback.
        watchdog.stop()
        watchdog.close()

def run(watchdog):
    bus = None
    try:
        bus = open_bus()
        print('MSP hardware I2C0 ready, GPIO48/49, 100000 Hz')
    except OSError as error:
        print('MSP not ready at boot; camera continues:',error)
    pipeline = PipeLine(rgb888p_size=RGB888P_SIZE, display_size=DISPLAY_SIZE, display_mode=DISPLAY_MODE)
    detector = None
    server = None
    bridge = None
    nic = None
    status = {"found":0,"x":50,"confidence":0,"height":0,
              "i2c_ok":False,"tracking":True,"wifi_command_link":False}
    tracker = TargetTracker()
    def set_tracking(enabled):
        command(0x43 if enabled else 0x44)
        status["tracking"] = enabled
    def command(code):
        if cfg.MSP_PROTOCOL != 2:
            raise RuntimeError("MSP firmware needs version 2")
        try:
            if bridge and bridge.command(code):
                status['command_route']='Ai-WB2 TCP'
            else:
                if bus is None:
                    raise OSError('MSP I2C not ready')
                bus.writeto(0x10, bytes((0xC3, code, 0xC3^code)))
                status['command_route']='I2C'
            if code==0x13:
                status["tracking"]=True
            status["i2c_ok"] = True
        except OSError:
            status["i2c_ok"] = False
            raise
    def jpeg():
        # Channel 1 is dedicated to browser preview. Channel 0 is bound to
        # the local display; channel 2 is planar RGB for the AI model.
        small = pipeline.sensor.snapshot(chn=1)
        for d in detections:
            x = int(float(d[2])*cfg.PREVIEW_WIDTH/RGB888P_SIZE[0])
            y = int(float(d[3])*cfg.PREVIEW_HEIGHT/RGB888P_SIZE[1])
            w = int((float(d[4])-float(d[2]))*cfg.PREVIEW_WIDTH/RGB888P_SIZE[0])
            h = int((float(d[5])-float(d[3]))*cfg.PREVIEW_HEIGHT/RGB888P_SIZE[1])
            if w>0 and h>0:
                small.draw_rectangle(x,y,w,h,color=(0,255,80),thickness=2)
        return bytes(small.compress(quality=cfg.JPEG_QUALITY))
    tuning=RobotTuning(lambda:bus,command)
    try:
        try:
            nic = wifi_start(cfg,watchdog.feed)
            if cfg.MSP_WIFI_ENABLED:
                bridge = RobotWifiBridge(cfg.MSP_WIFI_PORT)
        except Exception as e:
            print("WiFi startup failed; detector continues:", e)
        watchdog.feed()
        last_web_retry = None if nic is not None else time.ticks_ms()
        # The browser has its own preview. USB framebuffer streaming must not
        # depend on an IDE being attached during standalone power-on.
        pipeline.create(sensor=PreviewSensor(),to_ide=False)
        watchdog.feed()
        print('ROBOT camera pipeline ready')
        detector = PersonDetectionApp(KMODEL_PATH, MODEL_INPUT_SIZE, LABELS, ANCHORS,
            confidence_threshold=CONFIDENCE_THRESHOLD, nms_threshold=NMS_THRESHOLD,
            rgb888p_size=RGB888P_SIZE, display_size=pipeline.get_display_size())
        detector.config_preprocess()
        watchdog.feed()
        print('ROBOT detector ready')
        last_send = time.ticks_ms()
        last_log = last_send
        last_i2c_recover = last_send
        last_telemetry=last_send
        last_network_check=last_send
        last_join=last_send
        last_address=None
        sequence = 0
        first_frame=True
        while True:
            watchdog.feed()
            os.exitpoint()
            frame = pipeline.get_frame()
            detections = detector.run(frame)
            if first_frame:
                print('ROBOT first inference ready')
                first_frame=False
            # Deliver the inference result before OSD drawing and display.
            # These operations are only visual and must not delay the servo.
            now=time.ticks_ms()
            status['uptime_ms']=now
            if nic is not None and time.ticks_diff(now,last_network_check)>=1000:
                last_network_check=now
                try:
                    address=nic.ifconfig()[0]
                    connected=(cfg.WIFI_MODE!='sta' or nic.isconnected()) and address not in ('0.0.0.0','')
                    status.update({'wifi_mode':cfg.WIFI_MODE,'wifi_connected':connected,
                                   'ip':address if connected else ''})
                    if connected and address!=last_address:
                        print('ROBOT network ready: http://%s/'%address)
                        last_address=address
                    if cfg.WIFI_MODE=='sta' and not connected and time.ticks_diff(now,last_join)>=15000:
                        last_join=now
                        join_station(nic,cfg,watchdog.feed,attempts=1)
                except OSError:
                    status['wifi_connected']=False
            retry_ms = 2000 if nic is not None else 10000
            if server is None and (last_web_retry is None or
                                   time.ticks_diff(now, last_web_retry) >= retry_ms):
                last_web_retry = now
                try:
                    if nic is None:
                        nic = wifi_start(cfg,watchdog.feed)
                    if cfg.MSP_WIFI_ENABLED and bridge is None:
                        bridge=RobotWifiBridge(cfg.MSP_WIFI_PORT)
                    server = RobotWeb(command, cfg.HTTP_PORT,
                                      set_tracking=set_tracking,tuning=tuning)
                    print("Robot web: http://%s/" % nic.ifconfig()[0])
                except Exception as e:
                    print("Robot web retry:", e)
            state = tracker.update(detections,RGB888P_SIZE[0],RGB888P_SIZE[1],now)
            status.update({"found":state[0],"x":state[1],"confidence":state[2],"height":state[3]})
            if time.ticks_diff(now,last_send)>=cfg.VISION_INTERVAL_MS:
                try:
                    wire_state = state if status["tracking"] else (0,50,0,0)
                    if bus is None:
                        raise OSError('MSP I2C not ready')
                    bus.writeto(0x10,vision_packet(wire_state,sequence,cfg.MSP_PROTOCOL))
                    status["i2c_ok"]=True
                except OSError as exc:
                    status["i2c_ok"]=False
                    if time.ticks_diff(now,last_i2c_recover)>=1000:
                        last_i2c_recover=now
                        try:
                            bus=open_bus()
                            print('MSP I2C reopened')
                        except OSError as recover_exc:
                            bus=None
                            print("I2C recover failed:", recover_exc)
                sequence=(sequence+1)&255
                last_send=now
            if time.ticks_diff(now,last_telemetry)>=500:
                last_telemetry=now
                try:
                    if bus is None:
                        raise OSError('MSP I2C not ready')
                    bus.writeto(0x10,b'\xc3\x40\x83')
                    time.sleep_ms(3)
                    status.update(decode_telemetry(bus.readfrom(0x10,16)))
                    status['msp_status_ok']=True
                except (OSError,ValueError) as exc:
                    status['msp_status_ok']=False
            tuning.poll(status)
            detector.draw_result(pipeline,detections)
            pipeline.show_image()
            if server:
                server.poll(status,jpeg)
            if bridge:
                bridge.poll()
                status['wifi_command_link']=bridge.connected()
            if time.ticks_diff(now,last_log)>=5000:
                print("ROBOT",status)
                last_log=now
            gc.collect()
    finally:
        # Cleanup errors must not prevent the startup supervisor from retrying.
        for resource,method in ((bridge,'close'),(server,'close'),
                                (detector,'deinit'),(pipeline,'destroy')):
            if resource:
                try:getattr(resource,method)()
                except Exception as error:print('Cleanup:',error)

if __name__ == "__main__":
    main()
