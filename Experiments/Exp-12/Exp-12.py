import cv2
import os
import matplotlib.pyplot as plt

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found!")
else:
    # Split image into RGB colour channels
    blue, green, red = cv2.split(img)

    # Calculate histograms for each channel
    hist_blue = cv2.calcHist([blue], [0], None, [256], [0, 256])
    hist_green = cv2.calcHist([green], [0], None, [256], [0, 256])
    hist_red = cv2.calcHist([red], [0], None, [256], [0, 256])

    # Display original image
    cv2.imshow("Original Image", img)

    # Display RGB intensity histograms
    plt.figure(figsize=(10, 5))

    plt.plot(hist_red, color='red', label='Red Channel')
    plt.plot(hist_green, color='green', label='Green Channel')
    plt.plot(hist_blue, color='blue', label='Blue Channel')

    plt.title("RGB Intensity Histograms")
    plt.xlabel("Pixel Intensity")
    plt.ylabel("Number of Pixels")
    plt.legend()
    plt.grid()
    plt.show()

    print("RGB intensity histograms displayed successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
