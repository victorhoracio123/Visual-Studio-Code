import cv2
import numpy as np
import matplotlib.pyplot as plt

imgGray = cv2.imread("opencv.png", 0)

imgRGB = cv2.imread("opencv.png", 1)

cv2.imshow("Imagen en gris", imgGray)

cv2.imshow("Imagen a color", imgRGB)

cv2.waitKey(0)