import cv2
import matplotlib.pyplot as plt

imagen = cv2.imread('Victor.png')
imagen = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

recorte = imagen[380:800, 500:800]

plt.imshow(recorte)
plt.axis('off')
plt.title('recorte')
plt.show()