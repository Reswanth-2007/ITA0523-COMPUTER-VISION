import cv2
import matplotlib.pyplot as plt

# Read the image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

# Check image loading
if img is None:
    print("Image not loaded successfully")

else:
    print("Image loaded successfully")

    # Calculate RGB histograms
    colors = ('b', 'g', 'r')
    labels = ('Blue', 'Green', 'Red')

    plt.figure(figsize=(10, 5))

    for i, color in enumerate(colors):
        hist = cv2.calcHist([img], [i], None, [256], [0, 256])

        plt.plot(hist, color=color, label=labels[i])

    # Display histogram
    plt.title("RGB Intensity Histogram")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.xlim([0, 256])
    plt.legend()
    plt.grid()
    plt.show()
