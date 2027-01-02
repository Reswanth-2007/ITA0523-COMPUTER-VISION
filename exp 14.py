import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded successfully")

else:
    print("Image loaded successfully")

    # Rotate image by 90 degrees clockwise
    rotate_90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Rotate image by 270 degrees clockwise
    rotate_270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Convert BGR to RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    rotate_90 = cv2.cvtColor(rotate_90, cv2.COLOR_BGR2RGB)
    rotate_270 = cv2.cvtColor(rotate_270, cv2.COLOR_BGR2RGB)

    # Display images side by side
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 3, 1)
    plt.imshow(img)
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.imshow(rotate_90)
    plt.title("90 Degree Rotation")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.imshow(rotate_270)
    plt.title("270 Degree Rotation")
    plt.axis("off")

    plt.tight_layout()
    plt.show()
