import cv2

image  = cv2.imread('IMG_7592.JPG')

if image is not None:
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY )
    cv2.imshow("Grayscale Image", gray)
    cv2.waitKey(0)
    cv2.destroyAllWindows() 
    name = input("Enter the name of the file to save (with extension, e.g., .jpg or .png): ")
    cv2.imwrite(name, gray)