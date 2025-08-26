import cv2
import numpy as np
import matplotlib.pyplot as plt

#Creamos imagenes
img = 0 * np.ones((30,30,3), dtype=np.uint8)

#Modificamos los pixeles especificos
#Canal rojo
img[4,5,0] = 255
img[5,5,0] = 255
img[6,5,0] = 255
img[7,5,0] = 255
img[8,6,0] = 255
img[9,6,0] = 255
img[10,6,0] = 255
img[11,7,0] = 255
img[10,8,0] = 255
img[9,8,0] = 255
img[8,8,0] = 255
img[7,9,0] = 255
img[6,9,0] = 255
img[5,9,0] = 255
img[4,9,0] = 255

fig =  plt.figure()
ax1 = fig.add_subplot(1, 2, 1)
ax1.imshow(img)
ax1.set_title('Imagen')

cv2.waitKey(0)