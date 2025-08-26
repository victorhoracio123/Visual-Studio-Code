import numpy as np
import matplotlib.pyplot as plt

#Crea una imagen RGB de 10x pixeles
img = 100 * np.zeros((10, 10, 3), dtype=np.uint8)

R = img[:, :, 0] #Color Rojo
G = img[:, :, 1] #Color Verde
B = img[:, :, 2] #Color Azul

R[0:2, 2:6] = 255
G[6:8, 4:7] = 255
B[:, :] = 0

img[:, :, 0] = R
img[:, :, 1] = G
img[:, :, 2] = B

plt.imshow(img)
plt.show()
