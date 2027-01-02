import cv2
import os
import matplotlib.pyplot as plt

# Read the original image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded successfully")

else:
    print("Image loaded successfully")

    # Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Save grayscale image
    filename = "Grayscale_Image.png"
    cv2.imwrite(filename, gray)

    # Verify file creation
    if os.path.exists(filename):
        print("Grayscale image saved successfully!")
    else:
        print("File not created")

    # Reduce both images to 50% size
    original_small = cv2.resize(img, None, fx=0.5, fy=0.5)
    gray_small = cv2.resize(gray, None, fx=0.5, fy=0.5)

    # Convert original image BGR to RGB
    original_small = cv2.cvtColor(original_small, cv2.COLOR_BGR2RGB)

    # Display images side by side
    plt.figure(figsize=(10, 5))

    plt.subplot(1, 2, 1)
    plt.imshow(original_small)
    plt.title("Original Image (50%)")
    plt.axis("off")

    plt.subplot(1, 2, 2)
    plt.imshow(gray_small, cmap="gray")
    plt.title("Grayscale Image (50%)")
    plt.axis("off")

    plt.tight_layout()
    plt.show()
