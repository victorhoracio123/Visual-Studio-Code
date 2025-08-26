import serial
import time
import cv2
import numpy as np

# --- Configuración del Puerto Serie ---
# ¡¡IMPORTANTE!! Cambia 'COM3' al puerto serie real de tu Arduino.
SERIAL_PORT = 'COM9'
BAUD_RATE = 9600

try:
    # Intenta establecer la conexión serial
    ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
    time.sleep(2)  # Dale tiempo al Arduino para reiniciarse y establecer la conexión
    print(f"Conexión serial establecida en {SERIAL_PORT}.")
except serial.SerialException as e:
    # Manejo de errores si la conexión falla
    print(f"ERROR: No se pudo conectar al puerto serie {SERIAL_PORT}. {e}")
    print("Asegúrate de que tu Arduino esté conectado, el puerto sea correcto y no esté en uso por otro programa (como el IDE de Arduino).")
    input("Presiona Enter para salir...")
    exit()

# --- Configuración de la Cámara ---
cap = cv2.VideoCapture(0)  # 0 se refiere a la cámara web predeterminada del sistema
if not cap.isOpened():
    print("ERROR: No se pudo abrir la cámara. Asegúrate de que no esté en uso y que esté conectada.")
    input("Presiona Enter para salir...")
    exit()

# --- Definición de los Botones Virtuales ---
BUTTON_COLOR_NORMAL = (150, 150, 150)  # Gris claro
BUTTON_COLOR_ACTIVE = (200, 200, 200)  # Gris más claro cuando está activo
TEXT_COLOR = (0, 0, 0)  # Negro
BUTTON_THICKNESS = 2
TEXT_SCALE = 0.8
TEXT_THICKNESS = 2

BUTTON_WIDTH = 150
BUTTON_HEIGHT = 50
BUTTON_SPACING = 20
BUTTON_START_X = 50
BUTTON_START_Y = 50

# Coordenadas de los botones
BUTTON_RECTS = {
    "ON": (BUTTON_START_X, BUTTON_START_Y, BUTTON_WIDTH, BUTTON_HEIGHT),
    "OFF": (BUTTON_START_X + BUTTON_WIDTH + BUTTON_SPACING, BUTTON_START_Y, BUTTON_WIDTH, BUTTON_HEIGHT)
}

current_led_state = "APAGADO"

# --- Función para Dibujar los Botones ---
def draw_buttons(frame):
    for label, (x, y, w, h) in BUTTON_RECTS.items():
        color = BUTTON_COLOR_NORMAL
        if (label == "ON" and current_led_state == "ENCENDIDO") or (label == "OFF" and current_led_state == "APAGADO"):
            color = BUTTON_COLOR_ACTIVE
        cv2.rectangle(frame, (x, y), (x + w, y + h), color, cv2.FILLED)
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 0), BUTTON_THICKNESS)
        text_size = cv2.getTextSize(label, cv2.FONT_HERSHEY_SIMPLEX, TEXT_SCALE, TEXT_THICKNESS)[0]
        text_x = x + (w - text_size[0]) // 2
        text_y = y + (h + text_size[1]) // 2
        cv2.putText(frame, label, (text_x, text_y), cv2.FONT_HERSHEY_SIMPLEX, TEXT_SCALE, TEXT_COLOR, TEXT_THICKNESS)

# --- Función de Callback para el Mouse ---
def mouse_callback(event, x, y, flags, param):
    global current_led_state
    if event == cv2.EVENT_LBUTTONDOWN:
        for label, (bx, by, bw, bh) in BUTTON_RECTS.items():
            if bx < x < bx + bw and by < y < by + bh:
                print(f"Botón '{label}' clickeado.")
                if label == "ON":
                    ser.write(b'H')  # Encender
                    current_led_state = "ENCENDIDO"
                    print("Comando 'H' enviado: LED ENCENDIDO.")
                elif label == "OFF":
                    ser.write(b'L')  # Apagar
                    current_led_state = "APAGADO"
                    print("Comando 'L' enviado: LED APAGADO.")

# --- Ventana de OpenCV y configuración de mouse ---
cv2.namedWindow('Control LED con Botones')
cv2.setMouseCallback('Control LED con Botones', mouse_callback)

# --- Bucle Principal ---
try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("ERROR: No se pudo leer el frame. Asegúrate de que la cámara funcione.")
            break

        frame = cv2.flip(frame, 1)  # Voltea horizontalmente el frame (efecto espejo)
        draw_buttons(frame)

        # Estado del LED
        cv2.putText(frame, f"Estado LED: {current_led_state}", (20, frame.shape[0] - 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)  # Amarillo brillante

        cv2.imshow('Control LED con Botones', frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            print("Saliendo del programa...")
            break
except KeyboardInterrupt:
    print("Programa interrumpido manualmente por el usuario (Ctrl+C).")
finally:
    ser.close()
    cap.release()
    cv2.destroyAllWindows()
    print("Puerto serial cerrado, cámara liberada y ventanas de OpenCV cerradas.")
