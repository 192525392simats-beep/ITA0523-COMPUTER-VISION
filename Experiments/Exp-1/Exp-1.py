
import cv2
import os

# Get the folder where this Python file is saved
folder = os.path.dirname(os.path.abspath(__file__))

# Read input image
image_path = os.path.join(folder, "input_image.png")
img = cv2.imread(image_path)

# Check image
if img is None:
    print("Error: Input image not found!")
else:
    print("Image loaded successfully!")

    # Rotate image by 90 degrees
    img90 = cv2.rotate(img, cv2.ROTATE_90_CLOCKWISE)

    # Rotate image by 180 degrees
    img180 = cv2.rotate(img, cv2.ROTATE_180)

    # Rotate image by 270 degrees
    img270 = cv2.rotate(img, cv2.ROTATE_90_COUNTERCLOCKWISE)

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("90 Degree Rotation", img90)
    cv2.imshow("180 Degree Rotation", img180)
    cv2.imshow("270 Degree Rotation", img270)

    # Save rotated images
    cv2.imwrite(os.path.join(folder, "rotated_90.jpg"), img90)
    cv2.imwrite(os.path.join(folder, "rotated_180.jpg"), img180)
    cv2.imwrite(os.path.join(folder, "rotated_270.jpg"), img270)

    print("All rotated images saved successfully!")

    # Wait and close windows
    cv2.waitKey(0)
    cv2.destroyAllWindows()
