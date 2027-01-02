
import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found!")
else:
    # Resize to half of original size
    half = cv2.resize(img, None, fx=0.5, fy=0.5,
                      interpolation=cv2.INTER_LINEAR)

    # Resize to twice the original size
    double = cv2.resize(img, None, fx=2, fy=2,
                        interpolation=cv2.INTER_LINEAR)

    cv2.imshow("Original Image", img)
    cv2.imshow("Half Size Image", half)
    cv2.imshow("Double Size Image", double)

    cv2.imwrite(os.path.join(folder, "half_size.jpg"), half)
    cv2.imwrite(os.path.join(folder, "double_size.jpg"), double)

    print("Images resized and saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
