import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded successfully")
else:
    # Convert BGR to RGB
    rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Split colour channels
    blue, green, red = cv2.split(img)

    # Display images
    plt.figure(figsize=(10, 6))

    plt.subplot(2, 2, 1)
    plt.imshow(gray, cmap='gray')
    plt.title("Grayscale Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(red, cmap='gray')
    plt.title("Red Channel")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(green, cmap='gray')
    plt.title("Green Channel")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(blue, cmap='gray')
    plt.title("Blue Channel")
    plt.axis("off")

    plt.tight_layout()
    plt.show()
