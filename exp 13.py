import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not loaded successfully")

else:
    print("Image loaded successfully")

    # Resize using Nearest Neighbour
    nearest = cv2.resize(img, None, fx=2, fy=2,
                         interpolation=cv2.INTER_NEAREST)

    # Resize using Bilinear Interpolation
    bilinear = cv2.resize(img, None, fx=2, fy=2,
                          interpolation=cv2.INTER_LINEAR)

    # Convert BGR to RGB
    img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    nearest = cv2.cvtColor(nearest, cv2.COLOR_BGR2RGB)
    bilinear = cv2.cvtColor(bilinear, cv2.COLOR_BGR2RGB)

    # Display images
    plt.figure(figsize=(12, 5))

    plt.subplot(1, 3, 1)
    plt.imshow(img)
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(1, 3, 2)
    plt.imshow(nearest)
    plt.title("Nearest Neighbour")
    plt.axis("off")

    plt.subplot(1, 3, 3)
    plt.imshow(bilinear)
    plt.title("Bilinear Interpolation")
    plt.axis("off")

    plt.tight_layout()
    plt.show()
