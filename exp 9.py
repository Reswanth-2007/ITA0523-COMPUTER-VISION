import cv2

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

# Check whether image is loaded successfully
if img is None:
    print("Image not loaded successfully")
else:
    print("Image loaded successfully")

    # Get image dimensions
    height, width, channels = img.shape

    print("Width:", width)
    print("Height:", height)
    print("Number of Channels:", channels)

    # Display image
    cv2.imshow("Original Image", img)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
