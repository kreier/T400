from machine import Pin, I2C
import network
import ssd1306
import time

import esp
esp.osdebug(None)

import gc
gc.collect()

try:
  from secrets import WIFI_SSID as ssid, WIFI_PASSWORD as password
except ImportError:
  ssid = 'YOUR_WIFI_SSID'
  password = 'YOUR_WIFI_PASSWORD'

i2c = I2C(scl=Pin(12), sda=Pin(14))
station = network.WLAN(network.STA_IF)
oled = ssd1306.SSD1306_I2C(128, 64, i2c)
oled.text('Connecting to:', 0, 0)
oled.text(ssid, 0, 8)
oled.show()

station.active(True)
station.connect(ssid, password)

timeout_s = 15
start = time.time()
while not station.isconnected():
  if time.time() - start > timeout_s:
    oled.text('Connection failed', 0, 16)
    oled.show()
    print('Connection timed out')
    break
  time.sleep_ms(200)

if station.isconnected():
  oled.text("Connected!", 0, 16)
  ip = station.ifconfig()[0]
  oled.text(ip, 0, 24)
  oled.show()
  print('Connection successful')
  print(station.ifconfig())

led = Pin(2, Pin.OUT)
