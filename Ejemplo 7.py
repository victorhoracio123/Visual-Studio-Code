#Importamos librerias

import numpy as np
import matplotlib.pyplot as plt

#Imagen negra de ejemplo
img = np.zeros((10,10,1), np.uint8)

#Cambiar el valor de algunos pixeles
img[0,1] = 255
img[2, 3] = 5
img[4, 5] = 175
img[6, 7] = 120

plt.imshow(img, cmap= 'gray')
plt.show()