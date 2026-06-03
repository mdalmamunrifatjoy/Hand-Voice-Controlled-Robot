import Arduino_Code as Ar
import take_speech
import control_by_Hand
import pyttsx3


def speech_control():
    sara = pyttsx3.init()
    sara.say(
        'Welcome to voice Control System! Please say left, right, forward or back to control the car. Best of '
        'luck')
    sara.runAndWait()
    while True:
        print('listening......')
        order = take_speech.micro()
        if 'right' in order:
            Ar.right()
        if 'left' in order:
            Ar.left()
        if 'forward' in order:
            Ar.forward()
        if 'back' in order:
            Ar.back()
        if 'stop' in order:
            Ar.stop()
        if 'by hand' in order:
            Ar.stop()
            sara = pyttsx3.init()
            sara.say('Alright, Thank you. Hand control will be started soon')
            sara.runAndWait()
            control_by_Hand.hand_control()
            break
        if 'exit' in order:
            exit()
        else:
            print("Didn't get it! Try again")

