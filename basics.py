import cv2 as cv

img = cv.imread("photos/frogboy.png")

#grayscale
gray = cv.cvtColor(img, cv.COLOR_BGR2GRAY)
cv.imshow("gray", gray)

#blur
blur = cv.GaussianBlur(img, (7,7), cv.BORDER_DEFAULT)

#edge cascade
canny = cv.Canny(blur, 125, 175)


#dilated
dilated = cv.dilate(canny, (3,3), iterations=1)
cv.imshow("dilated", dilated)





cv.waitKey(0)
cv.destroyAllWindows