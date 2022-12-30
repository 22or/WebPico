import led
import webserver

led.on()

server = webserver.Webserver()
server.connect('WIFI','PASSWORD')

server.listen()