import cv2

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not found!")
    exit()

# Rotate image by 180 degrees clockwise
rotated = cv2.rotate(img, cv2.ROTATE_180)

# Reduce both images by 50%
h, w = img.shape[:2]

original_small = cv2.resize(img, (w // 2, h // 2))
rotated_small = cv2.resize(rotated, (w // 2, h // 2))

# Display images side by side
combined = cv2.hconcat([original_small, rotated_small])

# Verify dimensions
print("Original dimensions:", img.shape)
print("Rotated dimensions:", rotated.shape)
print("Reduced dimensions:", rotated_small.shape)

# Display output
cv2.imshow("Original Image | Rotated 180 Degrees", combined)

# Save output images
cv2.imwrite("rotated_180.jpg", rotated_small)
cv2.imwrite("side_by_side.jpg", combined)

cv2.waitKey(0)
cv2.destroyAllWindows()
