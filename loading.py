import cv2

image  = cv2.imread('IMG_7592.JPG')

if image is None:
    print("Error: Could not load image.")
else:
    print("Image loaded successfully.")
    print(f"Image dimensions: {image.shape}")



# cv2.imshow("Loaded Image",image)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

if image is not None:
    w,h,c = image.shape
    print(f"Width: {w}, Height: {h}, Channels: {c}")


