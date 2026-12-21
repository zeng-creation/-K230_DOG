"""MSP connection on the board's verified hardware I2C0 pins."""
from machine import FPIOA,I2C

def open_bus():
    mux=FPIOA()
    mux.set_function(48,FPIOA.IIC0_SCL,pu=1)
    mux.set_function(49,FPIOA.IIC0_SDA,pu=1)
    # I2C(5) returned EPERM on the installed firmware, while hardware I2C0
    # repeatedly read valid MCU telemetry with the exact same wiring.
    return I2C(0,scl=48,sda=49,freq=100000)
