
import cv2

# Read input image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not found!")
    exit()

# Get original dimensions
h, w = img.shape[:2]

# Resize image to half size
half = cv2.resize(img, (w // 2, h // 2),
                  interpolation=cv2.INTER_AREA)

# Resize image to double size
double = cv2.resize(img, (w * 2, h * 2),
                    interpolation=cv2.INTER_CUBIC)

# Resize all images for side-by-side display
def display_size(image, height=300):
    h, w = image.shape[:2]
    width = int(w * height / h)
    return cv2.resize(image, (width, height))

original = display_size(img)
half_display = display_size(half)
double_display = display_size(double)

# Combine images side by side
combined = cv2.hconcat([original, half_display, double_display])

# Display output
cv2.imshow("Original | Half Size | Double Size", combined)

# Save resized images
cv2.imwrite("half_size.jpg", half)
cv2.imwrite("double_size.jpg", double)

# Save combined image
cv2.imwrite("resize_comparison.jpg", combined)

print("Image resizing completed successfully!")

cv2.waitKey(0)
cv2.destroyAllWindows()
