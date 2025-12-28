import cv2
from deepface import DeepFace
import random
import time

emotions=['angry','happy','sad','neutral','suprise']



#starting the webcam

cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    target_emotion=random.choice(emotions)
    #Start the countdown

    start_time= time.time()
    countdown = 3

    #Continue the game event if there is no display of the image!!!
    """  while countdown>0:
            
            if not ret:
                continue"""
    #Show the cowntdown:
    cv2.putText(frame,f"Mimic :{target_emotion.upper()}",(50, 50),cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)
    cv2.putText(frame,f"Starting in  :{countdown}",(50, 100),cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 2)
    cv2.imshow("Emotions challenge",frame)

    if time.time()-start_time>=1:
        countdown=countdown-1
        start_time = time.time()

    key = cv2.waitKey(1) & 0xFF
    if key==ord('q'):
        break
        """if key == ord('a'):""" 
    # This key is pressed if you want to analyse the image with DeepFace
    try:
        result = DeepFace.analyze(frame,actions=['emotion'],enforce_detection=False)
        detected = result[0]['dominant_emotion']
        # print("Detected Emotion:", result[0]['dominant_emotion'])
    except Exception as e:
        print("error",e)        
    print(f"Target: {target_emotion} | Detected: {detected}")
    if detected.lower() == target_emotion.lower():
        feedback = "✅ Correct!"
        color = (0, 255, 0)
    else:
        feedback = f"❌ You showed {detected.upper()}"
        color = (0, 0, 255)
cap.release()
cap.destroyAllWindows()



 
 