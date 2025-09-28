import cv2

image=cv2.imread("tom.png")

cv2.imshow("Original Image",image)
cv2.waitKey(0)

#bgr2grayscale

grayscale=cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
cv2.imshow("Grayscale Image",grayscale)
cv2.waitKey(0)
cv2.destroyAllWindows()