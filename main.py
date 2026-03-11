import cv2
import mediapipe as mp
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import pyautogui
import math
import time

pyautogui.FAILSAFE = False
screen_width, screen_height = pyautogui.size()

def calculate_distance(p1, p2, width, height):
    return math.hypot((p2.x - p1.x) * width, (p2.y - p1.y) * height)

def main():
    print("Starting Touchless Workspace Controller...")
    
    # Initialize MediaPipe HandLandmarker Tasks API
    base_options = python.BaseOptions(model_asset_path='hand_landmarker.task')
    options = vision.HandLandmarkerOptions(
        base_options=base_options,
        num_hands=1,
        running_mode=vision.RunningMode.IMAGE)
    detector = vision.HandLandmarker.create_from_options(options)

    print("Initializing camera...")
    cap = cv2.VideoCapture(0)
    
    if not cap.isOpened():
        print("Error: Could not open webcam.")
        return

    last_click_time = 0
    previous_y = None
    
    CLICK_COOLDOWN = 1.0
    PINCH_THRESHOLD = 40
    SWIPE_THRESHOLD = 15
    SCROLL_MULTIPLIER = 5

    print("\n--- Controls ---")
    print("1. Pinch (Thumb + Index finger) to Click")
    print("2. Move Hand Up/Down to Scroll")
    print("3. Press 'q' in the video window to quit")
    print("----------------\n")

    while True:
        success, frame = cap.read()
        if not success:
            break

        frame = cv2.flip(frame, 1)
        h, w, c = frame.shape
        
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)
        
        # Pass the image to the detector
        detection_result = detector.detect(mp_image)

        if detection_result.hand_landmarks:
            for hand_landmarks in detection_result.hand_landmarks:
                # Draw landmarks manually since draw_landmarks expects legacy solutions format
                for landmark in hand_landmarks:
                    cx, cy = int(landmark.x * w), int(landmark.y * h)
                    cv2.circle(frame, (cx, cy), 2, (255, 0, 255), cv2.FILLED)

                # Landmarks index 4 is thumb tip, 8 is index tip, 0 is wrist
                thumb_tip = hand_landmarks[4]
                index_tip = hand_landmarks[8]
                wrist = hand_landmarks[0]

                distance = calculate_distance(thumb_tip, index_tip, w, h)
                
                cx = int((thumb_tip.x + index_tip.x) / 2 * w)
                cy = int((thumb_tip.y + index_tip.y) / 2 * h)
                
                if distance < PINCH_THRESHOLD:
                    cv2.circle(frame, (cx, cy), 15, (0, 255, 0), cv2.FILLED)
                    current_time = time.time()
                    if current_time - last_click_time > CLICK_COOLDOWN:
                        print("Pinch detected -> Performing Left Click")
                        pyautogui.click()
                        last_click_time = current_time
                else:
                    cv2.circle(frame, (cx, cy), 15, (255, 0, 0), 2)
                    
                current_y_pixel = int(wrist.y * h)
                if previous_y is not None:
                    delta_y = current_y_pixel - previous_y
                    if abs(delta_y) > SWIPE_THRESHOLD:
                        scroll_amount = int(-delta_y * SCROLL_MULTIPLIER)
                        pyautogui.scroll(scroll_amount)
                        msg = "Scrolling UP" if scroll_amount > 0 else "Scrolling DOWN"
                        cv2.putText(frame, msg, (10, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
                        
                previous_y = current_y_pixel

        cv2.imshow('Touchless Workspace Controller', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()
    print("Controller stopped.")

if __name__ == "__main__":
    main()
