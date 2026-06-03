import pyttsx3
import take_speech
import control_by_Hand
import speech as sp
sara = pyttsx3.init()
sara.say(
    'Welcome to Car Control System! I am sara, a assistance to drive the car. Would you like to '
    'drive the car? Please say yes')
sara.runAndWait()
while True:
    print('listening......')
    order = take_speech.micro()
    if 'yes' in order:
        sara = pyttsx3.init()
        sara.say('Alright, Thank you. Please let me know, How would you like to drive? Control it By Hand or Voice')
        sara.runAndWait()
    if 'hand' in order:
        sara = pyttsx3.init()
        sara.say('Alright, Thank you. Hand control will be started soon')
        sara.runAndWait()
        control_by_Hand.hand_control()
        break
    if 'by voice' in order:
        sara = pyttsx3.init()
        sara.say('Alright, Thank you. Voice control will be started soon')
        sara.runAndWait()
        sp.speech_control()
        break
    if 'exit' in order:
        exit()
