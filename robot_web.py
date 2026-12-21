"""Small bounded HTTP server. poll() never waits for a client.

Frames and commands use separate short connections. Slow browsers cannot
take ownership of the detector loop. All commands require a per-boot token.
"""
import socket
import time
import os
import json
try:
    import ubinascii as binascii
except ImportError:
    import binascii

COMMANDS = {
    "STOP": 0x10, "DISARM": 0x15, "CAL_EXIT": 0x36,
    "ARM":0x14,"FOLLOW":0x13,"GO":0x19,"BACK":0x20,
    "LEFT":0x11,"RIGHT":0x12,"WAKEUP":0x18,"SWING":0x21,
    "GETDOWN":0x22,"SIT":0x23,"SLEEP":0x24,"FAST":0x26,
    "STAND":0x25,"SCRATCH":0x28,
    "CAL1":0x30,"CAL2":0x31,"CAL3":0x32,"CAL4":0x33,
    "CAL_PLUS":0x34,"CAL_MINUS":0x35,
    "TEST1":0x37,"TEST2":0x38,"TEST3":0x39,"TEST4":0x3A,
    "PAN_CENTER":0x41,"PAN_REVERSE":0x42,
}

from robot_page import HTML

TRACK_COMMANDS = {"TRACK_ON", "TRACK_OFF"}

def join_station(nic,config,progress=None,attempts=3):
    if nic.isconnected():return True
    for attempt in range(attempts):
        if progress:progress()
        # The installed firmware can fail its first cold-boot join before
        # the AP scan cache is ready. A fresh scan and bounded retries also
        # cover association succeeding before DHCP supplies an address.
        try:nic.scan()
        except OSError as error:print('WiFi scan:',error)
        nic.connect(config.STA_SSID,config.STA_PASSWORD)
        deadline=time.ticks_ms()
        while not nic.isconnected() and time.ticks_diff(time.ticks_ms(),deadline)<4000:
            if progress:progress()
            time.sleep_ms(100)
        if nic.isconnected():return True
    return False

def wifi_start(config,progress=None):
    import network
    if config.WIFI_MODE == "sta":
        if not config.STA_SSID:
            raise ValueError("Set STA_SSID and STA_PASSWORD in robot_config.py")
        # active(False) is unsupported by this RT-Smart firmware. stop() is
        # the AP API, and also removes a hotspot left by a previous soft boot.
        network.WLAN(network.AP_IF).stop()
        nic = network.WLAN(network.STA_IF)
        nic.active(True)
        nic.config(auto_reconnect=True)
        join_station(nic,config,progress)
    else:
        nic = network.WLAN(network.AP_IF)
        nic.active(True)
        nic.config(ssid=config.AP_SSID, key=config.AP_PASSWORD)
    print("WiFi:", config.WIFI_MODE, nic.ifconfig())
    return nic

class RobotWeb:
    def __init__(self, send_command, port=80, host="0.0.0.0", set_tracking=None,tuning=None):
        self.send_command = send_command
        self.set_tracking = set_tracking
        self.tuning=tuning
        self.token = binascii.hexlify(os.urandom(16)).decode()
        self.html = HTML.replace("__TOKEN__", self.token).encode("utf-8")
        self.clients = []
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        try:
            self.sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.sock.bind(socket.getaddrinfo(host, port)[0][-1])
            self.sock.listen(3)
            self.sock.setblocking(False)
        except Exception:
            self.sock.close()
            raise

    def close_client(self, c):
        try:
            c[0].close()
        except OSError:
            pass
        if c in self.clients:
            self.clients.remove(c)

    def response(self, c, code, mime, body):
        if isinstance(body, str):
            body = body.encode()
        header = ("HTTP/1.1 %s\r\nContent-Type: %s\r\nContent-Length: %d\r\n"
                  "Cache-Control: no-store\r\nConnection: close\r\n"
                  "X-Content-Type-Options: nosniff\r\n\r\n" % (code, mime, len(body))).encode()
        c[2] = [memoryview(header), memoryview(body)]
        c[3] = 0

    def handle(self, c, status, make_jpeg):
        try:
            head,body=bytes(c[1]).split(b'\r\n\r\n',1)
            lines = head.decode().split("\r\n")
            method, path, version = lines[0].split(" ")
            path = path.split("?", 1)[0]
            headers = {}
            for line in lines[1:]:
                if ":" in line:
                    k, v = line.split(":", 1)
                    headers[k.strip().lower()] = v.strip()
        except (ValueError, UnicodeError):
            self.response(c, "400 Bad Request", "text/plain", "Bad request")
            return
        if method == "GET" and path == "/":
            self.response(c, "200 OK", "text/html; charset=utf-8", self.html)
        elif method == "GET" and path == "/status":
            self.response(c, "200 OK", "application/json", json.dumps(status))
        elif method=='GET' and path=='/tuning' and self.tuning is not None:
            self.response(c,'200 OK','application/json',json.dumps(self.tuning.state()))
        elif method=='POST' and path.startswith('/tuning/'):
            if headers.get('x-robot-key')!=self.token:
                self.response(c,'403 Forbidden','application/json','{"ok":false,"error":"token"}')
            elif self.tuning is None:
                self.response(c,'503 Unavailable','application/json','{"ok":false,"error":"tuning unavailable"}')
            else:
                try:
                    result=self.tuning.handle(path[8:],json.loads(body.decode()))
                    self.response(c,'200 OK','application/json',json.dumps(result))
                except (ValueError,TypeError) as error:
                    self.response(c,'400 Bad Request','application/json',json.dumps({'ok':False,'error':str(error)}))
                except Exception as error:
                    self.response(c,'503 Unavailable','application/json',json.dumps({'ok':False,'error':str(error)}))
        elif method == "GET" and path == "/frame.jpg":
            try:
                self.response(c, "200 OK", "image/jpeg", make_jpeg())
            except Exception as e:
                print("Preview failed:", e)
                self.response(c, "503 Unavailable", "text/plain", "Frame unavailable")
        elif method == "POST" and path.startswith("/cmd/"):
            name = path[5:]
            if headers.get("x-robot-key") != self.token:
                self.response(c, "403 Forbidden", "application/json", '{"ok":false,"error":"token"}')
            elif name not in COMMANDS and name not in TRACK_COMMANDS:
                self.response(c, "400 Bad Request", "application/json", '{"ok":false,"error":"command"}')
            else:
                try:
                    if name in TRACK_COMMANDS:
                        if self.set_tracking is None:
                            raise RuntimeError("tracking unavailable")
                        self.set_tracking(name == "TRACK_ON")
                    else:
                        self.send_command(COMMANDS[name])
                    self.response(c, "200 OK", "application/json", '{"ok":true}')
                except Exception as e:
                    self.response(c, "503 Unavailable", "application/json", json.dumps({"ok":False,"error":str(e)}))
        else:
            self.response(c, "404 Not Found", "text/plain", "Not found")

    def poll(self, status, make_jpeg):
        now = time.ticks_ms()
        # At most one accept and one request per client per inference iteration.
        try:
            conn, _ = self.sock.accept()
            conn.setblocking(False)
            if len(self.clients) >= 3:
                conn.close()
            else:
                self.clients.append([conn, bytearray(), None, 0, now])
        except OSError:
            pass
        for c in self.clients[:]:
            if time.ticks_diff(now, c[4]) > 2000:
                self.close_client(c)
                continue
            try:
                if c[2] is None:
                    data = c[0].recv(512)
                    if not data:
                        # CanMV nonblocking sockets can return b'' while a
                        # request is still arriving; the age limit above
                        # closes truly idle or disconnected clients.
                        continue
                    c[1].extend(data)
                    if len(c[1]) > 1536:
                        self.close_client(c)
                        continue
                    if b"\r\n\r\n" in c[1]:
                        # A JSON body can arrive after its headers in another
                        # TCP packet. Never execute a partial tuning request.
                        head,body=bytes(c[1]).split(b'\r\n\r\n',1)
                        try:
                            lengths=[line.split(b':',1)[1].strip() for line in head.split(b'\r\n')[1:]
                                     if line.lower().startswith(b'content-length:')]
                            length=int(lengths[0]) if lengths else 0
                            if len(lengths)>1 or length<0 or length>1024:raise ValueError()
                        except ValueError:
                            self.response(c,'400 Bad Request','text/plain','Invalid body length')
                            continue
                        if len(body)>=length:self.handle(c, status, make_jpeg)
                if c[2] is not None:
                    parts = c[2]
                    if not parts:
                        self.close_client(c)
                        continue
                    sent = c[0].send(parts[0][c[3]:c[3]+8192])
                    if sent == 0:
                        continue
                    c[3] += sent
                    if c[3] == len(parts[0]):
                        parts.pop(0)
                        c[3] = 0
                    if not parts:
                        self.close_client(c)
            except OSError as e:
                if not e.args or e.args[0] not in (11, 35, 10035, 110, 116):
                    self.close_client(c)

    def close(self):
        for c in self.clients[:]:
            self.close_client(c)
        self.sock.close()
