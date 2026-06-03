#Import Library and speech file
from pyfirmata2 import Arduino
import speech as sp

#Define Computer Port for communication
comport = ('COM_PORT')
board = Arduino(comport)

#Declare Motor Driver PINS
Enable_PinR = board.get_pin('d:13:o')
Enable_PinL = board.get_pin('d:12:o')
left_Back = board.get_pin('d:11:p')
left_ford = board.get_pin('d:10:p')
right_ford = board.get_pin('d:5:p')
right_Back = board.get_pin('d:6:p')

#Define Motor speed
speed = 0.4

#When car should stop
def stop():
    Enable_PinR.write(0)
    Enable_PinL.write(0)
    left_Back.write(0)
    left_ford.write(0)
    right_Back.write(0)
    right_ford.write(0)

#when car should go forward
def forward():
    Enable_PinR.write(1)
    Enable_PinL.write(1)
    right_ford.write(speed)
    left_ford.write(speed)
    left_Back.write(0)
    right_Back.write(0)

#when car should go backward
def back():
    Enable_PinR.write(1)
    Enable_PinL.write(1)
    left_Back.write(speed)
    right_Back.write(speed)
    left_ford.write(0)
    right_ford.write(0)

#To turn right
def right():
    Enable_PinR.write(1)
    Enable_PinL.write(1)
    right_ford.write(speed)
    left_Back.write(0)
    left_ford.write(0)
    right_Back.write(0)

#To turn left
def left():
    Enable_PinR.write(1)
    Enable_PinL.write(1)
    left_ford.write(speed)
    left_Back.write(0)
    right_Back.write(0)
    right_ford.write(0)

#Declare fingers for 'stop','forward', 'backward', 'right', 'left'
def car(fingerUp):
    if fingerUp == [0, 0, 0, 0, 0]:
        stop()
    elif fingerUp == [1, 1, 1, 1, 1]:
        forward()
    elif fingerUp == [0, 1, 1, 1, 0]:
        back()
    elif fingerUp == [1, 0, 0, 0, 0]:
        right()
    elif fingerUp == [0, 0, 0, 0, 1]:
        left()
    elif fingerUp == [0, 0, 0, 1, 0]:
        stop()
        sp.speech_control()
