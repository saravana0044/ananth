
from ultralytics import YOLO
import cv2

# Load YOLO model
model = YOLO("yolov8n.pt")

# Read image
image_path = "image.png"
image = cv2.imread(image_path)

if image is None:
    print("Error: Image not found!")
    exit()

# Perform object detection
results = model(image)

# Draw bounding boxes
annotated_image = results[0].plot()

# Display output
cv2.imshow("Object Detection - Image", annotated_image)

# Save detected image
cv2.imwrite("detected_image.jpg", annotated_image)

cv2.waitKey(0)
cv2.destroyAllWindows()
