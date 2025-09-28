import cv2

image=cv2.imread("tom.png")

cv2.imshow("Original image",image)
cv2.waitKey(0)

#gaussian blur

gaussianblur=cv2.GaussianBlur(image,(7,7),0)
cv2.imshow("Gaussian blur",gaussianblur)
cv2.waitKey(0)

#median blur

medianblur=cv2.medianBlur(image,5)
cv2.imshow("Median Blur",medianblur)
cv2.waitKey(0)

#bilateral blur

bilateralblur=cv2.bilateralFilter(image,9,75,75)
cv2.imshow("bilateral blur", bilateralblur)
cv2.waitKey(0)

cv2.destroyAllWindows()