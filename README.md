<h1 align="center">🖐️ AI Hand-Gesture PC Controller</h1>

<p align="center">
  <img src="screenshot.png" alt="AI Hand Gesture Controller in Action" width="600"/>
</p>

<p align="center">
  A Computer Vision-powered desktop application that allows you to control your Windows mouse, scroll, and click using real-time hand gestures.
</p>

## 🚀 Features

- **Cursor Control:** Point your index finger to smoothly move the mouse across your screen.
- **Smart Clicking:** Pinch your thumb and index finger together to left-click. Pinch your thumb and middle finger to right-click. Anti-spam cooldowns prevent accidental double-clicks.
- **Air Scrolling:** Hold up a "peace sign" (index + middle finger) and move your hand up/down to scroll web pages and documents!
- **Sci-Fi HUD:** Features a real-time Heads Up Display overlay on the camera feed showing the active mode and interaction zones.
- **Smoothing Algorithm:** Uses mathematical interpolation and momentum smoothing to map small camera movements to the entire screen without extreme jitter.

## 🛠️ Technology Stack

- **Python 3**
- **OpenCV (`cv2`)**: For capturing webcam feed and rendering the HUD overlay.
- **Google MediaPipe**: For lighting-fast, 3D hand-landmark detection (tracking 21 points on the hand in real-time).
- **PyAutoGUI**: For executing system-level mouse movements and clicks.

## ⚙️ Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/kiran10299/AI-Hand-Gesture-Controller.git
   cd AI-Hand-Gesture-Controller
   ```

2. **Install the required dependencies:**
   ```bash
   pip install opencv-python mediapipe==0.10.14 pyautogui
   ```

3. **Run the controller:**
   ```bash
   python gesture_mouse.py
   ```

4. **Controls:**
   - **Move Mouse:** Only Index Finger pointing UP.
   - **Left Click:** Pinch Thumb + Index Finger.
   - **Right Click:** Pinch Thumb + Middle Finger (Keep Index Down).
   - **Scroll:** Index Finger + Middle Finger pointing UP (Move hand up or down past the yellow boundary lines).
   - **Quit:** Press `q` while the camera window is active.
