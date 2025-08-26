import cv2

#Leemos la imagen
imagen = cv2.imread('dibujo.png')
imagen = cv2.cvtColor(imagen, cv2.COLOR_BGR2RGB)

#Redimensionamos la imagen
imagen1 = cv2.resize(imagen, None, fx=0.5 ,fy=0.5) #Reducion al 50%
imagen2 = cv2.resize(imagen, None, fx=1.5 ,fy=1.5) #Reducion al 150%

#Lineas
linea = cv2.line(imagen1, (535,97),(576,230), (255,0,255), thickness=3, lineType=cv2.LINE_AA)

#Circulo
circulo = cv2.circle(imagen1, (540,97), 70, (255,255,0), thickness=1, lineType=cv2.LINE_AA)

#Rectangulo
rectangulo = cv2.rectangle(imagen1, (505,212), (690,283), (0,255,0), thickness=3, lineType=cv2.LINE_AA)

#Texto
texto = 'Robot detectado'
tpletra = cv2.FONT_ITALIC
tmletra = 1.1
color = (0,150,200)
grosor = 2

cv2.putText(imagen1, texto, (497, 325), tpletra, tmletra, color, grosor)
cv2.imshow('Imagen Original', imagen1)
cv2.waitKey(0)