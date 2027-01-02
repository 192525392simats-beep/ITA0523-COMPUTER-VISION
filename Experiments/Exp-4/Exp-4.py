
import cv2

# Read input image
img = cv2.imread("input_image.png")

if img is None:
    print("Image not found!")
else:
    # Rotate image by exactly 270 degrees clockwise
    rotated = cv2.rotate(
        img,
        cv2.ROTATE_90_COUNTERCLOCKWISE
    )

    # Display original and rotated images
    cv2.imshow("Original Image", img)
    cv2.imshow("270 Degree Clockwise Rotation", rotated)

    # Save rotated image
    cv2.imwrite("rotated_270_clockwise.jpg", rotated)

    print("Image rotated by 270 degrees clockwise!")
    print("Output saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
