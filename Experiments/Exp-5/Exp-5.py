
import cv2

# Read input colour image
img = cv2.imread("input_image.png")

if img is None:
    print("Image not found!")
else:
    # Convert colour image into grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Display both images
    cv2.imshow("Original Colour Image", img)
    cv2.imshow("Grayscale Image", gray)

    # Save grayscale image
    cv2.imwrite("grayscale_image.jpg", gray)

    print("Colour image converted into grayscale successfully!")
    print("Grayscale image saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
