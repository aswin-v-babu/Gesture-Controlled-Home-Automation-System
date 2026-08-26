# Gesture Controlled Home Automation System

A hand gesture-based home automation system that lets users control home appliances (lights and a fan) through real-time hand gesture recognition, without physical switches or remotes.

## Overview

This project uses computer vision to detect hand gestures via a webcam and translates them into control signals for an Arduino microcontroller, which in turn switches connected appliances on or off. The number of fingers shown to the camera determines which appliance is toggled, offering a touchless, intuitive way to interact with the home environment.

Originally developed as a final year BSc Computer Science project at Nilgiri College of Arts and Science (2024).

## Features

- Real-time hand gesture detection and tracking using computer vision
- Finger-count-based control mapping across two connected devices (e.g. a light and a fan)
- Serial communication between the recognition system and an Arduino board
- Simple, extensible architecture for adding more gestures or devices

## Tech Stack

- **Language:** Python
- **Computer Vision:** OpenCV, MediaPipe
- **Hardware Communication:** PyFirmata (Arduino Firmata protocol)
- **Microcontroller:** Arduino (Firmata-compatible board)

## How It Works

1. A webcam captures a live video feed.
2. MediaPipe/OpenCV detect the hand and track landmark positions.
3. The system counts extended fingers to determine the intended gesture.
4. The gesture is mapped to a command and sent to the Arduino board over serial (via PyFirmata).
5. The Arduino toggles the corresponding output pin, switching the connected device on or off.

## Repository Structure

```
gesture-home-automation/
├── main.py             # Captures video, detects hand landmarks, and interprets gestures
├── Device.py            # Handles serial communication with the Arduino and device control logic
├── requirements.txt
├── LICENSE
├── .gitignore
└── README.md
```

## Setup

1. Install the required Python packages:
   ```
   pip install -r requirements.txt
   ```
2. Flash the Arduino board with the StandardFirmata sketch (available in the Arduino IDE under **File > Examples > Firmata > StandardFirmata**). This project controls the board directly over the Firmata protocol via PyFirmata, so no custom Arduino sketch is required.
3. Connect the Arduino board and update the COM port in `Device.py` to match your system.
4. Run `main.py` to start gesture detection.

## Gesture Mapping

| Fingers shown | Device 1 (pin 12) | Device 2 (pin 3) |
|---|---|---|
| 0 | Off | Off |
| 1 | On | Off |
| 2 | Off | On |
| 3 | On | On |

## Future Enhancements

- Improved gesture recognition accuracy using machine learning
- Support for a wider range of gestures and devices
- Voice control as a complementary input method
- A dedicated mobile application for remote monitoring and control

## Collaboration

This project was developed as a group project at Nilgiri College of Arts and Science, alongside Ali Akbar P, Ajin A J, Thakkiyudheen, and Muhammed Riyas.

## License

This project is licensed under the MIT License.
