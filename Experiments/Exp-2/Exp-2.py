
import cv2

# Read input image
img = cv2.imread("input_image.png")

if img is None:
    print("Image not found!")
else:
    # Select rectangular ROI using mouse
    roi = cv2.selectROI("Select ROI", img)

    x, y, w, h = roi

    if w > 0 and h > 0:
        # Copy selected region
        selected = img[y:y+h, x:x+w].copy()

        # Paste ROI at another location
        paste_x = img.shape[1] - w
        paste_y = 0

        img[paste_y:paste_y+h,
            paste_x:paste_x+w] = selected

        # Display images
        cv2.imshow("Original Image", cv2.imread("input_image.png"))
        cv2.imshow("Selected ROI", selected)
        cv2.imshow("Final Image - ROI Pasted", img)

        # Save output
        cv2.imwrite("roi_output.jpg", img)
        cv2.imwrite("selected_roi.jpg", selected)

        print("ROI copied and pasted successfully!")

        cv2.waitKey(0)
        cv2.destroyAllWindows()
    else:
        print("No ROI selected!")
