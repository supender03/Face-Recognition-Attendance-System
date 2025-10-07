from deepface import DeepFace
import cv2
import os
import pandas as pd
from datetime import datetime

# Load known faces
known_faces_dir = "static/images"
known_embeddings = []
names = []
def recognize_face(image_path):
    try:
        result = DeepFace.find(img_path=image_path, db_path="static/images", enforce_detection=False)
        if len(result) > 0 and len(result[0]) > 0:
            identity_path = result[0].iloc[0]["identity"]
            name = os.path.splitext(os.path.basename(identity_path))[0]
            return name, identity_path  # return both
        else:
            return "Unknown", None
    except Exception as e:
        return f"Error: {str(e)}", None
for filename in os.listdir(known_faces_dir):
    if filename.endswith(".jpg") or filename.endswith(".png"):
        path = os.path.join(known_faces_dir, filename)
        obj = DeepFace.represent(img_path=path, model_name="VGG-Face", enforce_detection=False)[0]
        known_embeddings.append(obj["embedding"])
        names.append(os.path.splitext(filename)[0])

# Start webcam
cap = cv2.VideoCapture(0)
attendance = []

while True:
    ret, frame = cap.read()
    if not ret:
        break

    results = DeepFace.extract_faces(img_path=frame, enforce_detection=False)

    for face in results:
        embedding = DeepFace.represent(img_path=face["face"], model_name="VGG-Face", enforce_detection=False)[0]["embedding"]
        result = DeepFace.find(img_path=face["face"], db_path=known_faces_dir, model_name="VGG-Face", enforce_detection=False)
        
        if len(result[0]) > 0:
            identity_path = result[0].iloc[0]["identity"]
            base_name = os.path.basename(identity_path)              
            name = os.path.splitext(base_name)[0]                    
            if name not in [entry[0] for entry in attendance]:
                now = datetime.now().strftime("%H:%M:%S")
                attendance.append((name, now))
                print(f"Recognized: {name} at {now}")

    cv2.imshow("Attendance", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

# Save to CSV
df = pd.DataFrame(attendance, columns=["Name", "Time"])
df.to_csv("attendance.csv", index=False)
