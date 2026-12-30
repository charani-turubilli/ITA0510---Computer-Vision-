import cv2

# Read the image
img = cv2.imread("image.jpg")

# Check whether image is loaded
if img is None:
    print("Image not found")
else:
    # Display original image
    cv2.imshow("Original Image", img)

    # Apply Gaussian Blur
    blur = cv2.GaussianBlur(img, (15, 15), 0)

    # Display blurred image
    cv2.imshow("Gaussian Blurred Image", blur)

    # Save blurred image
    cv2.imwrite("blur_image.jpg", blur)

    print("Image loaded successfully")
    print("Gaussian Blur applied successfully")
    print("Blurred image saved successfully")

    # Wait for key press
    cv2.waitKey(0)

    # Close windows
    cv2.destroyAllWindows()
