
import cv2

# Read image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-02-27 153059.png")

if img is None:
    print("Image not found!")
    exit()

# Resize using three interpolation methods
nearest = cv2.resize(img, (400, 400), interpolation=cv2.INTER_NEAREST)

bilinear = cv2.resize(img, (400, 400), interpolation=cv2.INTER_LINEAR)

bicubic = cv2.resize(img, (400, 400), interpolation=cv2.INTER_CUBIC)

# Display results
cv2.imshow("Original Image", img)
cv2.imshow("Nearest Neighbour", nearest)
cv2.imshow("Bilinear Interpolation", bilinear)
cv2.imshow("Bicubic Interpolation", bicubic)

# Save images
cv2.imwrite("nearest.png", nearest)
cv2.imwrite("bilinear.png", bilinear)
cv2.imwrite("bicubic.png", bicubic)

cv2.waitKey(0)
cv2.destroyAllWindows()
