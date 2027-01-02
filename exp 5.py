
import cv2

# Read the input colour image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

# Check image
if img is None:
    print("Image not found!")
    exit()

# Convert colour image into grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Reduce image size by 50%
def resize_image(image):
    h, w = image.shape[:2]
    return cv2.resize(image, (w // 2, h // 2))

original = resize_image(img)
gray = resize_image(gray)

# Convert grayscale to BGR for side-by-side display
gray_color = cv2.cvtColor(gray, cv2.COLOR_GRAY2BGR)

# Display both images side by side
combined = cv2.hconcat([original, gray_color])

cv2.imshow("Colour Image | Grayscale Image", combined)

# Save grayscale image
cv2.imwrite(
    r"C:\Users\nagin\OneDrive\Pictures\Screenshots\grayscale_image.jpg",
    gray
)

# Save combined image
cv2.imwrite(
    r"C:\Users\nagin\OneDrive\Pictures\Screenshots\colour_and_grayscale.jpg",
    combined
)

print("Image converted into grayscale successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()
