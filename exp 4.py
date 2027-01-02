
import cv2

# Read input image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not found!")
    exit()

# Rotate image by 270 degrees clockwise
rotated = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

# Reduce image size by 50%
def resize_image(image):
    h, w = image.shape[:2]
    return cv2.resize(image, (w // 2, h // 2))

original = resize_image(img)
rotated = resize_image(rotated)

# Make both images equal in height
def same_height(image, height=300):
    h, w = image.shape[:2]
    width = int(w * height / h)
    return cv2.resize(image, (width, height))

original = same_height(original)
rotated = same_height(rotated)

# Display images side by side
combined = cv2.hconcat([original, rotated])

cv2.imshow("Original Image | Rotated 270 Degrees", combined)

# Save rotated output
cv2.imwrite(
    r"C:\Users\nagin\OneDrive\Pictures\Screenshots\rotated_270_clockwise.jpg",
    rotated
)

# Save side-by-side output
cv2.imwrite(
    r"C:\Users\nagin\OneDrive\Pictures\Screenshots\combined_output.jpg",
    combined
)

print("Image rotated by 270 degrees clockwise successfully!")
print("Output images saved successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()
