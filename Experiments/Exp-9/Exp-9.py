import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found or failed to load!")
else:
    # Get image dimensions
    height, width = img.shape[:2]

    # Get number of channels
    channels = img.shape[2] if len(img.shape) == 3 else 1

    # Display image information
    print("Image loaded successfully!")
    print("Image Width:", width)
    print("Image Height:", height)
    print("Number of Channels:", channels)

    # Display the image
    cv2.imshow("Input Image", img)

    cv2.waitKey(0)
    cv2.destroyAllWindows()
