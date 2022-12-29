import led
import webserver

led = led.LED()
led.on()

server = webserver.Webserver(led)
server.connect('WIFI','PASSWORD')
server.listen()