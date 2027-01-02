import cv2
import matplotlib.pyplot as plt

# Read the original image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded successfully")

else:
    print("Image loaded successfully")

    # 1. Rotate image by 90 degrees
    rotated = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # 2. Resize image to 50%
    resized = cv2.resize(img, None, fx=0.5, fy=0.5)

    # 3. Convert image to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Convert BGR images to RGB
    original = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    rotated = cv2.cvtColor(rotated, cv2.COLOR_BGR2RGB)
    resized = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)

    # Display all images
    plt.figure(figsize=(12, 8))

    plt.subplot(2, 2, 1)
    plt.imshow(original)
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(rotated)
    plt.title("90 Degree Rotated Image")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(resized)
    plt.title("Resized Image (50%)")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(gray, cmap="gray")
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.tight_layout()
    plt.show()

    # Save processed images
    cv2.imwrite("Rotated_Image.png", cv2.cvtColor(rotated, cv2.COLOR_RGB2BGR))
    cv2.imwrite("Resized_Image.png", resized)
    cv2.imwrite("Grayscale_Image.png", gray)

    print("All processed images saved successfully!")
