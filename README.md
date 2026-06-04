# Hand-Voice-Controlled-Robot Car
An Arduino-based robotic car controlled in real-time using Python, OpenCV (Hand Gestures), and Vosk (Offline Voice Commands).
# 🚗 Hand and Voice Control System with AI Assistant

### 📌 About The Project
This repository contains the source code and documentation for a hardware-software integrated system. The core objective of this project is to control an Arduino-based robotic car using real-time **Hand Gestures** and offline **Voice Commands** through a Python-based AI assistant. The system uses Computer Vision (`cvzone`, `OpenCV`) to detect hand gestures and map them to directional commands, while the offline voice assistant (`Vosk`, `pyttsx3`) provides a hands-free alternative control mechanism.

### 🎥 Live Video Demonstration
Here is a short video demonstration of the working hardware prototype. 
*(Note: The background audio and presentation are in my native language, but the visual demonstration clearly shows the real-time response of the hardware).*
👉 **[Watch the Live Project Demonstration on LinkedIn](https://www.linkedin.com/posts/almamunrifatjoy_classproject-ugcPost-7385299496324390912-htH7/?utm_source=share&utm_medium=member_desktop&rcm=ACoAADZWCeQB7H1_yLhtgg7hqwI266fSF5b4vFA)**

### ⚙️ Hardware Components
* Arduino Uno
* Motor Driver
* DC Motors
* Standard Robot Car Chassis
* Bluetooth Module (HC-05 / HC-06) for wireless serial communication

### 💻 Tech Stack & Libraries
* **Language:** Python 3.x, C++ (Arduino)
* **Computer Vision:** `opencv-python`, `cvzone`
* **Hardware Communication:** `pyfirmata2`
* **Speech Processing:** `vosk` (Offline recognition), `pyttsx3`, `pyaudio`

### 🚀 How to Run the Project

**1. Hardware Setup:**
* Upload the **StandardFirmata** sketch to your Arduino Uno via the Arduino IDE (`File > Examples > Firmata > StandardFirmata`).
* Connect the hardware components as per the motor driver logic and pair the Bluetooth module with your PC.

**2. Software Setup:**
* Clone this repository.
* Install the required Python dependencies: 
```bash
  pip install opencv-python cvzone pyfirmata2 vosk pyttsx3 pyaudio
```
Download the Audio Model: Download the lightweight offline speech model vosk-model-small-en-us-0.15 from the Official Vosk Models Page (https://alphacephei.com/vosk/models). Extract the downloaded .zip file and place the vosk-model-small-en-us-0.15 folder in the same root directory as your Python scripts.

**3. Configuration:**
* Open Arduino_Code.py and update the comport variable with your Arduino's active COM port (e.g., 'COM4').
* Open control_by_Hand.py and set cv2.VideoCapture(0) to 1 if you are using an external USB webcam instead of the built-in camera.

**4. Execute:**
Run the main script to start the AI assistant:
```bash
python main.py
```
