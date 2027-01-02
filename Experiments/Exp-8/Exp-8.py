import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found!")
else:
    # Get original image dimensions
    height, width = img.shape[:2]
    print("Original Image Dimensions:", width, "x", height)

    # Rotate image by 180 degrees clockwise
    rotated = cv2.rotate(img, cv2.ROTATE_180)

    # Get rotated image dimensions
    new_height, new_width = rotated.shape[:2]
    print("Rotated Image Dimensions:", new_width, "x", new_height)

    # Display original and rotated images
    cv2.imshow("Original Image", img)
    cv2.imshow("Rotated Image - 180 Degrees", rotated)

    # Save rotated image
    cv2.imwrite(os.path.join(folder, "rotated_180.jpg"), rotated)

    print("Image rotated and saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
