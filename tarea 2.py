import pytesseract
import cv2

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

cap = cv2.VideoCapture(0)
while True:
    _, frame = cap.read()
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)
    print("Texto detectado: ", text.strip())

    cv2.imshow("Detección de Texto en tiempo real", gray)
    if cv2.waitKey(1) == 27:  # Tecla ESC
        break
cap.release()
cv2.destroyAllWindows()