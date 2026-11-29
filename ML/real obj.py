'''
from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")

# Open video file
video = cv2.VideoCapture(0)

if not video.isOpened():
    print("Error: Cannot open video!")
    exit()

while True:

    # Read video frame
    ret, frame = video.read()

    if not ret:
        break

    # Perform object detection
    results = model(frame)
    print(results[0])
    # Draw bounding boxes
    annotated_frame = results[0].plot()

    # Display video
    cv2.imshow("Object Detection - Video", annotated_frame)

    # Press Q to exit
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release resources
video.release()
cv2.destroyAllWindows()'''
'''
import cv2
from fer import FER

# Initialize emotion detection model
detector = FER(mtcnn=False)

# Open webcam
camera = cv2.VideoCapture(0)

if not camera.isOpened():
    print("Camera not detected!")
    exit()

print("Real-Time Emotion Detection Started")
print("Press Q to exit")

while True:

    ret, frame = camera.read()

    if not ret:
        break

    # Detect faces and emotions
    results = detector.detect_emotions(frame)

    for face in results:

        x, y, w, h = face["box"]
        emotions = face["emotions"]

        # Find dominant emotion
        emotion = max(emotions, key=emotions.get)

        confidence = emotions[emotion] * 100

        # Draw rectangle around face
        cv2.rectangle(
            frame,
            (x, y),
            (x + w, y + h),
            (0, 255, 0),
            2
        )

        # Display emotion
        label = f"{emotion}: {confidence:.1f}%"

        cv2.putText(
            frame,
            label,
            (x, y - 10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )

    # Display webcam
    cv2.imshow("Real-Time Emotion Detection", frame)

    # Press Q to close
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

camera.release()
cv2.destroyAllWindows()
'''

import cv2
import numpy as np
from ultralytics import YOLO

# Load YOLOv8 Pose model
model = YOLO("yolov8n-pose.pt")


# Open webcam
cap = cv2.VideoCapture(0)

def classify_pose(keypoints):
    # COCO keypoint indexes
    # 5 = left shoulder
    # 6 = right shoulder
    # 11 = left hip
    # 12 = right hip
    # 13 = left knee 
    # 14 = right knee
    # 15 = left ankle
    # 16 = right ankle

    def get_point(index):
        return keypoints[index]

    left_shoulder = get_point(5)
    right_shoulder = get_point(6)
    left_hip = get_point(11)
    right_hip = get_point(12)
    left_knee = get_point(13)
    right_knee = get_point(14)
    left_ankle = get_point(15)
    right_ankle = get_point(16)

    # Check keypoint visibility
    required = [
        left_shoulder, right_shoulder,
        left_hip, right_hip,
        left_knee, right_knee,
        left_ankle, right_ankle
    ]

    # if any(p[2] < 0.35 for p in required):
    #     return "Unknown"

    # Average body points
    shoulder_y = (left_shoulder[1] + right_shoulder[1]) / 2
    hip_y = (left_hip[1] + right_hip[1]) / 2
    knee_y = (left_knee[1] + right_knee[1]) / 2
    ankle_y = (left_ankle[1] + right_ankle[1]) / 2

    # Body alignment
    body_height = abs(ankle_y - shoulder_y)
    print(body_height)
    if body_height < 1:
        return "Unknown"

    # Sitting: hips and knees are at similar vertical levels
    if abs(hip_y - knee_y) < body_height * 0.25:
        return "Sitting"

    # Standing: hips are above knees and ankles
    if hip_y < knee_y and knee_y < ankle_y:
        return "Standing"

    # Lying down: body is relatively horizontal
    shoulder_x = (left_shoulder[0] + right_shoulder[0]) / 2
    hip_x = (left_hip[0] + right_hip[0]) / 2

    if abs(hip_x - shoulder_x) > body_height * 0.8:
        return "Lying Down"

    return "Unknown"


while cap.isOpened():

    ret, frame = cap.read()

    if not ret:
        break

    # YOLO pose prediction
    results = model(frame, conf=0.5, verbose=False)

    for result in results:

        if result.keypoints is None:
            continue

        keypoints_data = result.keypoints.data.cpu().numpy()

        for person in keypoints_data:

            # Classify human posture
            pose = classify_pose(person)

            # Get bounding boxes
            if result.boxes is not None:
                for box in result.boxes.xyxy.cpu().numpy():
                    x1, y1, x2, y2 = map(int, box)

                    cv2.rectangle(
                        frame,
                        (x1, y1),
                        (x2, y2),
                        (0, 255, 0),
                        2
                    )

                    cv2.putText(
                        frame,
                        pose,
                        (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX,
                        0.8,
                        (0, 255, 0),
                        2
                    )

            # Draw pose skeleton
            for point in person:
                x, y, confidence = point

                if confidence > 0.5:
                    cv2.circle(
                        frame,
                        (int(x), int(y)),
                        4,
                        (0, 0, 255),
                        -1
                    )

    cv2.imshow("Human Position Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()