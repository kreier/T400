# Complete project details at https://RandomNerdTutorials.com

try:
  import usocket as socket
except ImportError:
  import socket

from machine import Pin

led = Pin(2, Pin.OUT)

def web_page():
  if led.value() == 1:
    gpio_state = "ON"
  else:
    gpio_state = "OFF"

  html = """<html><head>
  <title>ESP Web Server</title>
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <link rel="icon" href="data:,">
  <style>html{font-family: Helvetica; display:inline-block; margin: 0px auto; text-align: center;}
  h1{color: #0F3376; padding: 2vh;}
  p{font-size: 1.5rem;}
  .button{display: inline-block; background-color: #e7bd3b; border: none; border-radius: 4px; color: white; padding: 16px 40px; text-decoration: none; font-size: 30px; margin: 2px; cursor: pointer;}
  .button2{background-color: #4286f4;}</style>
  </head>
  <body>
  <h1>ESP Web Server</h1>
  <p>GPIO state: <strong>""" + gpio_state + """</strong></p>
  <p><a href="/?led=on"><button class="button">ON</button></a></p>
  <p><a href="/?led=off"><button class="button button2">OFF</button></a></p>
  </body></html>"""
  return html

s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
s.bind(('', 80))
s.listen(5)

while True:
  conn, addr = s.accept()
  try:
    print('Got a connection from %s' % str(addr))
    request = conn.recv(1024).decode('utf-8', 'ignore')
    print('Content = %s' % request)
    first_line = request.split('\r\n', 1)[0]
    if 'GET /?led=on ' in first_line:
      print('LED ON')
      led.value(1)
    elif 'GET /?led=off ' in first_line:
      print('LED OFF')
      led.value(0)
    response = web_page()
    conn.send(b'HTTP/1.1 200 OK\r\n')
    conn.send(b'Content-Type: text/html\r\n')
    conn.send(b'Connection: close\r\n\r\n')
    conn.sendall(response.encode('utf-8'))
  finally:
    conn.close()


