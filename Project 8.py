import cv2
import numpy as np

image = cv2.imread('image.jpg')

if image is None:
    print("Error: Image not found")
    exit()

cv2.imshow("Original Image", image)

(h, w) = image.shape[:2]
center = (w // 2, h // 2)

matrix = cv2.getRotationMatrix2D(center, 45, 1.0)
rotated = cv2.warpAffine(image, matrix, (w, h))
cv2.imshow("Rotated Image", rotated)
cv2.imwrite("rotated.jpg", rotated)

cropped = image[100:400, 100:400]
cv2.imshow("Cropped Image", cropped)
cv2.imwrite("cropped.jpg", cropped)

bright = cv2.convertScaleAbs(image, alpha=1.2, beta=50)
cv2.imshow("Bright Image", bright)
cv2.imwrite("bright.jpg", bright)

cv2.waitKey(0)
cv2.destroyAllWindows()