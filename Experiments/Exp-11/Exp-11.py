import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found!")
else:
    # Convert image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Split image into individual colour channels
    blue, green, red = cv2.split(img)

    # Display original and grayscale images
    cv2.imshow("Original Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Display individual colour channels
    cv2.imshow("Blue Channel", blue)
    cv2.imshow("Green Channel", green)
    cv2.imshow("Red Channel", red)

    # Save output images
    cv2.imwrite(os.path.join(folder, "grayscale.jpg"), gray)
    cv2.imwrite(os.path.join(folder, "blue_channel.jpg"), blue)
    cv2.imwrite(os.path.join(folder, "green_channel.jpg"), green)
    cv2.imwrite(os.path.join(folder, "red_channel.jpg"), red)

    print("Grayscale and colour channels displayed successfully!")
    print("All output images saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
