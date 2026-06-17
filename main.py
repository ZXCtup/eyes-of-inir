import cv2
import mediapipe as mp
import time
from mediapipe.tasks import python
from mediapipe.tasks.python import vision
import niri_work

i = 1

COOLDOWN_SECONDS = 2.0  # Время кулдауна в секундах 
last_execution_time = 0  # Время последнего срабатывания функции

thumbs_up_detected = False
thumbs_down_detected = False
open_palm_detected = False
other_detected = False

def print_result(result: vision.GestureRecognizerResult, output_image: mp.Image, timestamp_ms: int):
    global thumbs_up_detected
    global thumbs_down_detected
    global other_detected
    global open_palm_detected
    if result.gestures:
        top_gesture = result.gestures[0][0]
        print(top_gesture)
        if top_gesture.category_name == "Thumb_Up":
            thumbs_up_detected = True
            return
        if top_gesture.category_name == "Thumb_Down":
            thumbs_down_detected = True
            return
        if top_gesture.category_name == "Open_Palm":
            open_palm_detected = True
            return
    other_detected = True

# Настройка MediaPipe
base_options = python.BaseOptions(model_asset_path=MODEL_PATH)
options = vision.GestureRecognizerOptions(
    base_options=base_options,
    running_mode=vision.RunningMode.LIVE_STREAM,
    result_callback=print_result
)

cap = cv2.VideoCapture(0)

with vision.GestureRecognizer.create_from_options(options) as recognizer:
    try:
        while cap.isOpened():
            start_time = time.time()
            
            success, frame = cap.read()
            if not success:
                break

            rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=rgb_frame)

            timestamp = int(time.time() * 1000)
            recognizer.recognize_async(mp_image, timestamp)

            current_time = time.time()

            if thumbs_up_detected:
                
                
                if current_time - last_execution_time > COOLDOWN_SECONDS and i%2 != 0:
                    niri_work.move_column_right()
                    print("лайк")
                    last_execution_time = current_time
                    thumbs_up_detected = False
                    i+=1
                else: i+=1
                       
            elif thumbs_down_detected:
                
                
                if current_time - last_execution_time > COOLDOWN_SECONDS and i%2 != 0:
                    niri_work.move_column_left()
                    print("лайк")
                    last_execution_time = current_time
                    thumbs_down_detected =False
                    i+=1
                else: i+=1

            elif open_palm_detected:
                
                if current_time - last_execution_time > COOLDOWN_SECONDS and i%2 != 0:
                    niri_work.fullscreen()
                    print("ладонь")
                    last_execution_time = current_time
                    open_palm_detected = False  # Обновляем время последнего вызова
                    i+=1
                else:i+=1


                    
            
            else:
                pass
            # Ограничение 5 FPS
            elapsed_time = time.time() - start_time
            sleep_time = 0.2 - elapsed_time
            if sleep_time > 0:
                time.sleep(sleep_time)
                
    except KeyboardInterrupt:
        print("\nОстановлено.")

cap.release()