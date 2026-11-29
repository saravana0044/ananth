import cv2

img= cv2.imread("Clips & img\\cherry.jpg")

cv2.imshow("My Image",img)

cv2.waitKey(0)
cv2.destroyAllWindows()

img=cv2.imread("Clips & img\\cherry.jpg")

gray= cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)   

_, segmented = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

contours, _ = cv2.findContours(
    segmented,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

result = img.copy()

cv2.drawContours(
    result,
    contours,
    -1,
    (0, 255, 0),
    2
)

cv2.imshow("Original Image",img)
cv2.imshow("Grayscale Image",gray)
cv2.imshow("Segmented Image",segmented)
cv2.imshow("Detected Image",result)

cv2.waitKey(0)
cv2.destroyAllWindows()


# vedio
import cv2
 
# Open the video file
cap = cv2.VideoCapture("cat.mp4")
 
# Check if the video was opened successfully
if not cap.isOpened():
    print("Error: Could not open video file.")
else:
    print("Video file opened successfully!")
 
# Read the first frame to confirm reading
ret, frame = cap.read()
 
if ret:
 
    # Display the frame using imshow
    cv2.imshow("First Frame", frame)
    cv2.waitKey(0)  # Wait for a key press to close the window
    cv2.destroyAllWindows()  # Close the window
else:
    print("Error: Could not read the frame.")
 
# Release the video capture object
cap.release()


import cv2
 
# Open the video file
cap = cv2.VideoCapture("Clips & img\\cat.mp4")
 
# Check if the video was opened successfully
if not cap.isOpened():
    print("Error: Could not open video file.")
else:
    print("Video file opened successfully!")
 
# Get video properties (e.g., frame count and frame width)
frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))  # Get total number of frames in the video
fps = cap.get(cv2.CAP_PROP_FPS)  # Get frames per second (FPS)
print(f"Total frames: {frame_count}, FPS: {fps}")
 
# Read and display each frame of the video
while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video")
        break
 
    # Display the frame
    cv2.imshow("Video Frame", frame)
 
    # Wait for 1ms for key press to continue or exit if 'q' is pressed
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
 
# Release the video capture object and close any OpenCV windows
cap.release()
cv2.destroyAllWindows()


import cv2
 
# Open the video file
cap = cv2.VideoCapture("Clips & img\\cat.mp4")
 
# Check if the video was opened successfully
if not cap.isOpened():
    print("Error: Could not open video file.")
    exit()
 
# Get frame width and height
frame_width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))
 
# Define the codec and create VideoWriter object
fourcc = cv2.VideoWriter_fourcc(*"XVID")
out = cv2.VideoWriter("cat.avi", fourcc, 20.0, (frame_width, frame_height))
""" 
filename: Name of the output video file (e.g., “output.mp4”).
fourcc: FourCC (Four Character Code) codec (e.g., “XVID”, “MJPG”, “MP4V”, “X264”).
fps: Frames per second (e.g., 30.0).
frame_size: Tuple specifying the frame width and height (e.g., (640, 480)).
isColor: Boolean (True for color, False for grayscale)
"""
while True:
    ret, frame = cap.read()
    if not ret:
        print("End of video or error occurred.")
        break
 
    # Write the frame to the output video file
    out.write(frame)
 
    # Display the frame
    cv2.imshow("Frame", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
 
# Release everything
cap.release()
out.release()
cv2.destroyAllWindows()


# webcam
import cv2
 
# Open the default webcam (0)
cap = cv2.VideoCapture(0)
 
# Check if the webcam was opened successfully
if not cap.isOpened():
    print("Error: Could not access the webcam.")
else:
    print("Webcam accessed successfully!")
 
# Read the first frame to confirm capturing
ret, frame = cap.read()
 
if ret:
 
    # Display the frame using imshow
    cv2.imshow("Captured Frame", frame)
    cv2.waitKey(0)  # Wait for a key press to close the window
    cv2.destroyAllWindows()  # Close the window
else:
    print("Error: Could not capture a frame.")
 
# Release the webcam
cap.release()