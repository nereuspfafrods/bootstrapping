import cv2 as cv
import pafy


# images how to rad
# img = cv.imread("photos/frogboy.png")
# cv.imshow("frog", img)

#how to read videos

capture = cv.VideoCapture('videos/reseling.mp4') # int (webcam or camera) or "path to the file"
while True:
    isTrue, frame = capture.read()
    cv.imshow('Video', frame)

    if cv.waitKey(20) & 0xFF ==  ord("d"): #if 20s or "d" is pressed break out
        break

capture.release
cv.destroyAllWindows()