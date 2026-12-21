# CanMV K230 settings. Copy this file and the two robot_*.py modules to /sdcard.
WIFI_MODE = "sta"                 # Join the user's router; do not start an AP.
AP_SSID = "RobotDog-K230"
AP_PASSWORD = "Dog230826"
STA_SSID = "IPhone 17 pro"
STA_PASSWORD = "zx2006721"
HTTP_PORT = 80
MSP_WIFI_PORT = 8081               # Ai-WB2 TCP command bridge, same hotspot.
MSP_WIFI_ENABLED = False           # Ai-WB2 deferred; commands use I2C.
PREVIEW_WIDTH = 320
PREVIEW_HEIGHT = 180
JPEG_QUALITY = 45
VISION_INTERVAL_MS = 50             # Up to 20 Hz target-coordinate updates.
WATCHDOG_SECONDS = 30              # Reset if the application stops advancing.
# Version 2 requires the robot_app.c MSP firmware from this project.
MSP_PROTOCOL = 2

