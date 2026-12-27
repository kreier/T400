from machine import Pin, I2C

# ESP32 Pin assignment:
# i2c = I2C(1, scl=Pin(22), sda=Pin(21), freq=400000)

# ESP8266 Pin assignment (T400 motorshield uses D1-D4):
i2c = I2C(scl=Pin(12), sda=Pin(14))
print('I2C devices found:', [hex(addr) for addr in i2c.scan()])
