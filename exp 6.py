
import cv2
import matplotlib.pyplot as plt

# Read input image
img = cv2.imread(r"C:\Users\nagin\OneDrive\Pictures\Screenshots\Screenshot 2026-12-31 212539.png")

if img is None:
    print("Image not found!")
    exit()

# Reduce image size by 50%
h, w = img.shape[:2]
img = cv2.resize(img, (w // 2, h // 2))

# Separate RGB channels
blue, green, red = cv2.split(img)

# Display original and separate channels
plt.figure(figsize=(10, 8))

plt.subplot(2, 2, 1)
plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
plt.title("Original Colour Image")
plt.axis("off")

plt.subplot(2, 2, 2)
plt.imshow(red, cmap="Reds")
plt.title("Red Channel")
plt.axis("off")

plt.subplot(2, 2, 3)
plt.imshow(green, cmap="Greens")
plt.title("Green Channel")
plt.axis("off")

plt.subplot(2, 2, 4)
plt.imshow(blue, cmap="Blues")
plt.title("Blue Channel")
plt.axis("off")

plt.tight_layout()
plt.show()

# Plot histograms of RGB channels
plt.figure(figsize=(10, 5))

plt.hist(red.ravel(), bins=256, color="red", alpha=0.5, label="Red")
plt.hist(green.ravel(), bins=256, color="green", alpha=0.5, label="Green")
plt.hist(blue.ravel(), bins=256, color="blue", alpha=0.5, label="Blue")

plt.title("RGB Channel Histogram")
plt.xlabel("Pixel Intensity")
plt.ylabel("Number of Pixels")
plt.legend()
plt.show()

# Save separated channels
cv2.imwrite("red_channel.jpg", red)
cv2.imwrite("green_channel.jpg", green)
cv2.imwrite("blue_channel.jpg", blue)

print("RGB channels separated and histograms plotted successfully!")
