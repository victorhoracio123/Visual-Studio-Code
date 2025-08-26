import cv2
import numpy as np
import matplotlib.pyplot as plt

#Creamos imagen
img = 100 * np.ones((10,10,3), dtype=np.uint8)

#Modificamos los pixeles especificos
#Canal rojo
img[4,5,0] = 255
img[4,4,0] = 0
img[5,4,0] = 255
img[5,5,0] = 0

#Canal verde
img[4,5,1] = 0
img[4,4,1] = 255
img[5,4,1] = 0
img[5,5,1] = 255

#Canal azul
img[4,5,2] = 255
img[4,4,2] = 255
img[5,4,2] = 0
img[5,5,2] = 0

#Realizamos el recorte
recorte = img[3:7, 3:7]

#Mostramos la imagen original y el recorte
fig = plt.figure()
ax1 = fig.add_subplot(1, 2, 1)
ax1.imshow(img)
ax1.set_title('imagen original')

ax2 = fig.add_subplot(1, 2, 2)
ax2.imshow(recorte)
ax2.set_title('recorte')
plt.show()

#Ahora con imagenes
imagen = cv2.imread('img.png')

rct = imagen[162:214, 264:343]
cv2.imshow('imagen original', imagen)
cv2.imshow('recort', rct)

cv2.waitKey(0)