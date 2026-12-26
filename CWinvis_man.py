import cv2
import numpy as np
import time

print(cv2.__version__)

raw_video = cv2.VideoCapture("video.mp4")

time.sleep(1)
count = 0
background = 0

for i in range(60):
    return_val, background = raw_video.read()
    if return_val == False:
        continue
background = np.flip(background,axis = 1)

while(raw_video.isOpened()):
    return_val, img = raw_video.read()
    if not return_val