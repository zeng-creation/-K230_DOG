"""Bounded TCP command channel from K230 to the Ai-WB2 on the MSP board."""
import socket
import time

class RobotWifiBridge:
    def __init__(self,port=8081,host='0.0.0.0'):
        self.sock=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
        self.sock.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR,1)
        self.sock.bind(socket.getaddrinfo(host,port)[0][-1])
        self.sock.listen(1);self.sock.setblocking(False)
        self.client=None;self.buffer=bytearray();self.tx=bytearray()
        self.last_seen=0;self.ready=False

    def drop(self):
        if self.client:
            try:self.client.close()
            except OSError:pass
        self.client=None;self.ready=False;self.buffer=bytearray();self.tx=bytearray()

    def connected(self):
        return self.ready and time.ticks_diff(time.ticks_ms(),self.last_seen)<6000

    def command(self,code):
        if not self.connected() or len(self.tx)>64:return False
        self.tx.extend(('!C%02X\n'%code).encode());return True

    def poll(self):
        try:
            client,_=self.sock.accept();client.setblocking(False)
            if self.client:client.close()
            else:self.client=client;self.last_seen=time.ticks_ms()
        except OSError:pass
        if not self.client:return
        if time.ticks_diff(time.ticks_ms(),self.last_seen)>6000:self.drop();return
        try:
            data=self.client.recv(128)
        except OSError as exc:
            if not exc.args or exc.args[0] not in (11,35,10035,110,116):self.drop();return
            data=b''
        try:
            if data:
                self.buffer.extend(data)
                while b'\n' in self.buffer:
                    line,rest=self.buffer.split(b'\n',1);self.buffer=bytearray(rest)
                    if line.strip()==b'MSP_READY':
                        self.last_seen=time.ticks_ms();self.ready=True
                        if len(self.tx)<64:self.tx.extend(b'!PING\n')
                if len(self.buffer)>128:self.drop();return
            if self.tx:
                sent=self.client.send(self.tx)
                if sent:del self.tx[:sent]
        except OSError as exc:
            if not exc.args or exc.args[0] not in (11,35,10035,110,116):self.drop()

    def close(self):self.drop();self.sock.close()
