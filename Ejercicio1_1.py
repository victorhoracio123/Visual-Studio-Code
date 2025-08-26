import cv2
import numpy as np

cap = cv2.VideoCapture(0)
_, prev_frame = cap.read()
prev_gray = cv2.cvtColor(prev_frame, cv2.COLOR_BGR2GRAY)

while True:
    _, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    diff = cv2.absdiff(prev_gray, gray)
    _, thresh = cv2.threshold(diff, 25, 255, cv2.THRESH_BINARY)
    prev_gray = gray
    
    cv2.imshow("Detección de Movimiento", thresh)
    if cv2.waitKey(1) == 27:  # Tecla ESC
        break

cap.release()
cv2.destroyAllWindows()