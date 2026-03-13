import cv2

# Load image
IMAGE_PATH = "/Users/shivampankajyadav/Developer/Road Monitoring system/hw measure/pothole.png"  # Your image with the marked pothole
PIXEL_TO_CM = 0.5               # Conversion factor, adjust as needed

image = cv2.imread(IMAGE_PATH)
if image is None:
    print("Error: Image not found")
    exit()

# Let user draw the bounding box manually
bbox = cv2.selectROI("Select Pothole", image, showCrosshair=True, fromCenter=False)
x, y, w, h = bbox

# Convert to cm
width_cm = w * PIXEL_TO_CM
height_cm = h * PIXEL_TO_CM

print(f"Pothole Width: {w} pixels ({width_cm} cm)")
print(f"Pothole Height: {h} pixels ({height_cm} cm)")

# Draw rectangle and show image
cv2.rectangle(image, (x, y), (x + w, y + h), (0, 255, 0), 2)
cv2.imshow("Pothole Measurement", image)
cv2.waitKey(0)
cv2.destroyAllWindows()