import cv2

""" image = cv2.imread("image.png")

cv2.imshow("My Image", image)

cv2.waitKey(0)
cv2.destroyAllWindows() """

# Read the image
image = cv2.imread("image.png")

# Convert image to grayscale
gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Apply thresholding
_, segmented = cv2.threshold(gray, 120, 255, cv2.THRESH_BINARY)

# Find contours
contours, _ = cv2.findContours(
    segmented,
    cv2.RETR_EXTERNAL,
    cv2.CHAIN_APPROX_SIMPLE
)

# Draw contours on original image
result = image.copy()

cv2.drawContours(
    result,
    contours,
    -1,
    (0, 255, 0),
    2
)

# Display images
cv2.imshow("Original Image", image)
cv2.imshow("Grayscale Image", gray)
cv2.imshow("Segmented Image", segmented)
cv2.imshow("Detected Object", result)

cv2.waitKey(0)
cv2.destroyAllWindows()

""" 
| Function             | Purpose                        |
| -------------------- | ------------------------------ |
| `cv2.imread()`       | Read image                     |
| `cv2.cvtColor()`     | Convert image color            |
| `cv2.threshold()`    | Separate foreground/background |
| `cv2.findContours()` | Find object boundaries         |
| `cv2.drawContours()` | Draw detected boundaries       |
| `cv2.imshow()`       | Display image                  |

 """

""" 
image = cv2.imread("image.png")

# Convert BGR to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Define color range
lower = (0, 100, 100)
upper = (10, 255, 255)

# Create mask
mask = cv2.inRange(hsv, lower, upper)

# Extract the object
result = cv2.bitwise_and(image, image, mask=mask)

cv2.imshow("Original", image)
cv2.imshow("Mask", mask)
cv2.imshow("Segmented Object", result)

cv2.waitKey(0)
cv2.destroyAllWindows() """