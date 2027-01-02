import cv2
import numpy as np

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded")
else:
    # Select Region of Interest (ROI)
    roi = cv2.selectROI("Select ROI", img, False)

    x, y, w, h = roi

    # Extract selected region
    cropped = img[y:y+h, x:x+w]

    # Save selected region
    cv2.imwrite("Selected_ROI.png", cropped)

    # Reduce image size by 50%
    original_small = cv2.resize(img, None, fx=0.5, fy=0.5)
    roi_small = cv2.resize(cropped, None, fx=0.5, fy=0.5)

    # Create side-by-side display
    height = max(original_small.shape[0], roi_small.shape[0])

    canvas = np.zeros((height, original_small.shape[1] +
                       roi_small.shape[1], 3), dtype=np.uint8)

    canvas[:original_small.shape[0], :original_small.shape[1]] = original_small
    canvas[:roi_small.shape[0], original_small.shape[1]:] = roi_small

    # Display images side by side
    cv2.imshow("Original Image and Selected ROI", canvas)

    print("ROI extracted and saved successfully!")
    print("ROI Width:", w)
    print("ROI Height:", h)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
