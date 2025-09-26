import cv2 as cv
import numpy as np

# creating a blank img
blank = np.zeros((500,500,3), dtype = "uint8")
# cv.imshow("blank", blank)

# draw a sqare
# blank[0:300, 0:500] = 255,0,0
# cv.imshow("color", blank)

# img = cv.imread("photos/frogboy")
# cv.imshow("frog", img)

#draw a rectangle
cv.rectangle(blank, (20,20), (250,300), (255,0,0), thickness=cv.FILLED)
cv.imshow("rect", blank)

#draw a circle
cv.circle(blank,(250,250), 70, (0,0,255), thickness= -1)
cv.imshow("circle", blank)


#drawing a line
cv.line(blank, (0,300),(250,20), (255,255,255), thickness=3)
cv.imshow("line", blank)

#text
cv.putText(blank, "Heyyyy", (225,225), cv.FONT_HERSHEY_TRIPLEX, 1.0, (255,255,255), 3)
cv.imshow("text", blank)

cv.waitKey(0)
cv.destroyAllWindows