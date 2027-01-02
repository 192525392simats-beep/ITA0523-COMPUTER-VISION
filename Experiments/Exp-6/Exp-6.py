
import cv2
import matplotlib.pyplot as plt

# Read input image
img = cv2.imread("input_image.png")

if img is None:
    print("Image not found!")
else:
    # Separate BGR channels
    blue, green, red = cv2.split(img)

    # Display original and RGB channels
    plt.figure(figsize=(10, 8))

    plt.subplot(2, 2, 1)
    plt.imshow(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    plt.title("Original Image")
    plt.axis("off")

    plt.subplot(2, 2, 2)
    plt.imshow(red, cmap="gray")
    plt.title("Red Channel")
    plt.axis("off")

    plt.subplot(2, 2, 3)
    plt.imshow(green, cmap="gray")
    plt.title("Green Channel")
    plt.axis("off")

    plt.subplot(2, 2, 4)
    plt.imshow(blue, cmap="gray")
    plt.title("Blue Channel")
    plt.axis("off")

    plt.tight_layout()
    plt.show()

    # Plot histograms
    plt.figure(figsize=(10, 6))

    plt.subplot(3, 1, 1)
    plt.hist(red.ravel(), 256, [0, 256])
    plt.title("Red Channel Histogram")

    plt.subplot(3, 1, 2)
    plt.hist(green.ravel(), 256, [0, 256])
    plt.title("Green Channel Histogram")

    plt.subplot(3, 1, 3)
    plt.hist(blue.ravel(), 256, [0, 256])
    plt.title("Blue Channel Histogram")

    plt.tight_layout()
    plt.show()

    # Save channel images
    cv2.imwrite("red_channel.jpg", red)
    cv2.imwrite("green_channel.jpg", green)
    cv2.imwrite("blue_channel.jpg", blue)

    print("RGB channels separated successfully!")
    print("Histograms plotted successfully!")
