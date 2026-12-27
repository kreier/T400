# Complete project details at https://RandomNerdTutorials.com

from machine import Pin
import network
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

station = network.WLAN(network.STA_IF)

station.active(True)
station.connect(ssid, password)

timeout_s = 15
start = time.time()
while not station.isconnected():
  if time.time() - start > timeout_s:
    print('Connection timed out')
    break
  time.sleep_ms(200)

if station.isconnected():
  print('Connection successful')
  print(station.ifconfig())

led = Pin(2, Pin.OUT)


