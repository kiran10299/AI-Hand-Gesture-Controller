import cv2
import mediapipe as mp
import pyautogui
import math
import time

# Disable pyautogui failsafe (moving to corner aborts) for smoother testing
pyautogui.FAILSAFE = False

# Screen dimensions
SCREEN_W, SCREEN_H = pyautogui.size()

# Initialize MediaPipe Hands
mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils

# Capture Webcam
cap = cv2.VideoCapture(0)

# Smoothing variables
prev_x, prev_y = 0, 0
curr_x, curr_y = 0, 0
smooth_factor = 5 # Higher is smoother but slower

# Click tracking
clicked = False
last_click_time = 0

print("Gesture Mouse Controller Started.")
print("Point your index finger to move the mouse.")
print("Pinch your thumb and index finger together to click.")
print("Press 'q' in the camera window to quit.")

while cap.isOpened():
    success, img = cap.read()
    if not success:
        break

    img = cv2.flip(img, 1)
    img_h, img_w, _ = img.shape

    frame_r = 100 
    cv2.rectangle(img, (frame_r, frame_r), (img_w - frame_r, img_h - frame_r), (255, 0, 255), 2)

    rgb_img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb_img)
    
    # HUD Variables
    mode_text = "Idle"
    mode_color = (255, 255, 255)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            mp_draw.draw_landmarks(img, hand_landmarks, mp_hands.HAND_CONNECTIONS)

            landmarks = hand_landmarks.landmark
            index_x, index_y = int(landmarks[8].x * img_w), int(landmarks[8].y * img_h)
            thumb_x, thumb_y = int(landmarks[4].x * img_w), int(landmarks[4].y * img_h)
            middle_x, middle_y = int(landmarks[12].x * img_w), int(landmarks[12].y * img_h)

            # Check which fingers are up
            index_up = landmarks[8].y < landmarks[6].y
            middle_up = landmarks[12].y < landmarks[10].y
            ring_up = landmarks[16].y < landmarks[14].y

            # 1. SCROLLING MODE (Index and Middle Finger Up)
            if index_up and middle_up and not ring_up:
                mode_text = "Scrolling"
                mode_color = (255, 255, 0)
                
                # Scroll based on the y-position of the fingers
                scroll_threshold_up = img_h // 2 - 50
                scroll_threshold_down = img_h // 2 + 50
                
                if index_y < scroll_threshold_up:
                    pyautogui.scroll(40) # Scroll Up
                    cv2.circle(img, (index_x, index_y), 15, (255, 255, 0), cv2.FILLED)
                elif index_y > scroll_threshold_down:
                    pyautogui.scroll(-40) # Scroll Down
                    cv2.circle(img, (index_x, index_y), 15, (255, 255, 0), cv2.FILLED)
                    
                # Draw a scroll boundary line on HUD
                cv2.line(img, (0, scroll_threshold_up), (img_w, scroll_threshold_up), (255, 255, 0), 1)
                cv2.line(img, (0, scroll_threshold_down), (img_w, scroll_threshold_down), (255, 255, 0), 1)

            # 2. MOVEMENT MODE (Only Index Finger Up)
            elif index_up and not middle_up:
                mode_text = "Moving"
                mode_color = (0, 255, 0)
                
                import numpy as np
                screen_x = np.interp(index_x, (frame_r, img_w - frame_r), (0, SCREEN_W))
                screen_y = np.interp(index_y, (frame_r, img_h - frame_r), (0, SCREEN_H))

                curr_x = prev_x + (screen_x - prev_x) / smooth_factor
                curr_y = prev_y + (screen_y - prev_y) / smooth_factor
                
                pyautogui.moveTo(curr_x, curr_y)
                prev_x, prev_y = curr_x, curr_y
                cv2.circle(img, (index_x, index_y), 15, mode_color, cv2.FILLED)

            # 3. CLICKING LOGIC
            # Left Click: Pinch Index and Thumb
            dist_left_click = math.hypot(index_x - thumb_x, index_y - thumb_y)
            if dist_left_click < 40:
                mode_text = "Left Click!"
                mode_color = (0, 0, 255)
                cv2.circle(img, (int((index_x+thumb_x)/2), int((index_y+thumb_y)/2)), 15, mode_color, cv2.FILLED)
                
                current_time = time.time()
                if not clicked and (current_time - last_click_time > 0.5):
                    pyautogui.click()
                    clicked = True
                    last_click_time = current_time
            else:
                clicked = False
                
            # Right Click: Pinch Middle and Thumb
            dist_right_click = math.hypot(middle_x - thumb_x, middle_y - thumb_y)
            if dist_right_click < 40 and not index_up:
                mode_text = "Right Click!"
                mode_color = (255, 0, 0)
                cv2.circle(img, (int((middle_x+thumb_x)/2), int((middle_y+thumb_y)/2)), 15, mode_color, cv2.FILLED)
                
                current_time = time.time()
                if not clicked and (current_time - last_click_time > 0.5):
                    pyautogui.rightClick()
                    clicked = True
                    last_click_time = current_time

    # Draw HUD Overlay
    cv2.rectangle(img, (10, 10), (350, 60), (0, 0, 0), -1)
    cv2.putText(img, f"Mode: {mode_text}", (20, 45), cv2.FONT_HERSHEY_SIMPLEX, 1, mode_color, 3)

    cv2.imshow("AI Hand Gesture Controller", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
