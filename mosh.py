import pandas as pd
import cv2 as cv 
import matplotlib.pyplot as plt 
import IPython.display as ipd

from glob import glob 
from tqdm.notebook import tqdm
import subprocess

i_file = "/Users/nellijapfafrode/Desktop/Bootstraping Repositories/OpenCV_experiments/videos/me.mov"
subprocess.run(["ffmpeg", "-i", i_file, "-qscale","0","me.mp4"])

cap = cv.VideoCapture("../me.mp4")
cv.imshow("video", cap)

cv.waitKey(0)
cv.destroyAllWindows