import cv2
import os

folder = os.path.dirname(os.path.abspath(__file__))
img = cv2.imread(os.path.join(folder, "input_image.png"))

if img is None:
    print("Image not found!")
else:
    # Select Region of Interest (ROI)
    height, width = img.shape[:2]

    x1, y1 = 100, 100
    x2, y2 = 300, 300

    roi = img[y1:y2, x1:x2]

    # Display original and ROI images
    cv2.imshow("Original Image", img)
    cv2.imshow("Selected ROI", roi)

    # Save the extracted ROI
    cv2.imwrite(os.path.join(folder, "roi_image.jpg"), roi)

    print("ROI extracted and saved successfully!")
    print("ROI Width:", roi.shape[1])
    print("ROI Height:", roi.shape[0])

    cv2.waitKey(0)
    cv2.destroyAllWindows()
