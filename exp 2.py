
import cv2

# Read image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-02-27 153059.png")

if img is None:
    print("Image not found!")
    exit()

# Select rectangular area
cv2.imshow("Select Area", img)
roi = cv2.selectROI("Select Area", img, False)
cv2.destroyWindow("Select Area")

x, y, w, h = roi

if w == 0 or h == 0:
    print("No area selected!")
    exit()

# Copy selected area
copy = img[y:y+h, x:x+w].copy()

# Paste at another location
img[50:50+h, 50:50+w] = copy

# Show and save output
cv2.imshow("Final Output", img)
cv2.imwrite("ROI_Output.png", img)

cv2.waitKey(0)
cv2.destroyAllWindows()
