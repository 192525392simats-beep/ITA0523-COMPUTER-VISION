
import cv2

# Read input image
img = cv2.imread("input_image.png")

if img is None:
    print("Image not found!")
else:
    # Resize dimensions
    width = 600
    height = 600

    # Nearest Neighbour Interpolation
    nearest = cv2.resize(
        img, (width, height),
        interpolation=cv2.INTER_NEAREST
    )

    # Bilinear Interpolation
    bilinear = cv2.resize(
        img, (width, height),
        interpolation=cv2.INTER_LINEAR
    )

    # Bicubic Interpolation
    bicubic = cv2.resize(
        img, (width, height),
        interpolation=cv2.INTER_CUBIC
    )

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Nearest Neighbour", nearest)
    cv2.imshow("Bilinear", bilinear)
    cv2.imshow("Bicubic", bicubic)

    # Save output images
    cv2.imwrite("nearest.jpg", nearest)
    cv2.imwrite("bilinear.jpg", bilinear)
    cv2.imwrite("bicubic.jpg", bicubic)

    print("All resized images saved successfully!")

    cv2.waitKey(0)
    cv2.destroyAllWindows()
