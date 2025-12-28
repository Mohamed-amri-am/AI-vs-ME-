import cv2
from deepface import DeepFace
import random
import time

# Emotion list
emotions = ['happy', 'sad', 'angry', 'surprise', 'neutral']

#Gained score:

score=0
total_rounds=0

# Open webcam
cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Cannot open webcam")
    exit()

while True:
    # 1. Choose a random emotion
    target_emotion = random.choice(emotions)
    
    # 2. Show message on screen
    start_time = time.time()
    countdown = 3

    while countdown > 0:
        ret, frame = cap.read()
        if not ret:
            continue

        # Show countdown and target
        cv2.putText(frame, f"Mimic: {target_emotion.upper()}!", (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 255), 3)

        cv2.putText(frame, f"Starting in: {countdown}", (50, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

        cv2.imshow("Emotion Challenge", frame)
        cv2.waitKey(1)

        # Wait 1 second
        if time.time() - start_time >= 1:
            countdown -= 1
            start_time = time.time()

    # 3. Capture the frame after countdown
    ret, frame = cap.read()
    if not ret:
        continue

    # 4. Analyze emotion
    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)
        detected = result[0]['dominant_emotion']
    except Exception as e:
        print("Detection failed:", e)
        continue

    # 5. Compare result
    print(f"Target: {target_emotion} | Detected: {detected}")
    if detected.lower() == target_emotion.lower():
        score+=1
        feedback = "✅ Correct!"
        color = (0, 255, 0)
    
    else:
        feedback = f"❌ You showed {detected.upper()}"
        color = (0, 0, 255)
    total_rounds+=1
    # 6. Show result
    for _ in range(60):  # Show result for ~2 seconds
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.putText(frame, feedback, (50, 50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)
        cv2.putText(frame, f"Score: {score}/{total_rounds}", (50, 150),
            cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)
        cv2.imshow("Emotion Challenge", frame)
        cv2.waitKey(1)

    # Press 'q' to quit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
