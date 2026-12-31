
import cv2

# Read the input image
image_path = r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-02-27 153059.png"

img = cv2.imread(image_path)

# Check whether image is loaded
if img is None:
    print("Error: Image not found!")
    exit()

# Rotate image by 90 degrees clockwise
r90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

# Rotate image by 180 degrees
r180 = cv2.rotate(img, cv2.ROTATE_180)

# Rotate image by 270 degrees clockwise
r270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Display original and rotated images
cv2.imshow("Original Image", img)
cv2.imshow("Rotated 90 Degrees", r90)
cv2.imshow("Rotated 180 Degrees", r180)
cv2.imshow("Rotated 270 Degrees", r270)

# Save the rotated images
cv2.imwrite("rotated_90.png", r90)
cv2.imwrite("rotated_180.png", r180)
cv2.imwrite("rotated_270.png", r270)

print("All rotated images saved successfully!")

# Wait for key press and close windows
cv2.waitKey(0)
cv2.destroyAllWindows()
