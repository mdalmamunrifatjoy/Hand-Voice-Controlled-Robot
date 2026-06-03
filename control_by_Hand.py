import cv2
import Arduino_Code as Ar
import pyttsx3
from cvzone.HandTrackingModule import HandDetector


def hand_control():
    sara = pyttsx3.init()
    sara.say(
        'Welcome to hand Control System! Please up your finger according to al-mamuns direction left, right, '
        'forward or back to control the car. Best of luck')
    sara.runAndWait()
    detector = HandDetector(detectionCon=0.8, maxHands=1)
    video = cv2.VideoCapture(0) #Use '0' or '1' to use device camera
    while True:
        ret, frame = video.read()
        frame = cv2.flip(frame, 1)
        hands, img = detector.findHands(frame)
        if hands:
            lmList = hands[0] #use '0' or '1' to select different hands
            fingerUp = detector.fingersUp(lmList)
            print(fingerUp)
            Ar.car(fingerUp)
            if fingerUp == [0, 0, 0, 0, 0]:
                cv2.putText(frame, 'Finger count:0', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [0, 1, 0, 0, 0]:
                cv2.putText(frame, 'Finger count:1', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [0, 1, 1, 0, 0]:
                cv2.putText(frame, 'Finger count:2', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [0, 1, 1, 1, 0]:
                cv2.putText(frame, 'Finger count:3', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [0, 1, 1, 1, 1]:
                cv2.putText(frame, 'Finger count:4', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [1, 1, 1, 1, 1]:
                cv2.putText(frame, 'Finger count:5', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
            elif fingerUp == [0, 0, 0, 1, 0]:
                cv2.putText(frame, 'Finger count:5', (20, 460), cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1,
                            cv2.LINE_AA)
                video.release()
                cv2.destroyAllWindows()
                break

        cv2.imshow("frame", frame)
        k = cv2.waitKey(1)
        if k == ord("k"):
            break

    video.release()
    cv2.destroyAllWindows()

