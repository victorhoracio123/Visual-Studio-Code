import cv2
import numpy as np
import tkinter as tk
from tkinter import filedialog, messagebox
import threading

def deteccion_harris(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray = np.float32(gray)
    dst = cv2.cornerHarris(gray, 2, 3, 0.04)
    dst = cv2.dilate(dst, None)
    resultado = img.copy()
    resultado[dst > 0.01 * dst.max()] = [0, 0, 255]
    return resultado

def deteccion_shitomasi(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    corners = cv2.goodFeaturesToTrack(gray, 100, 0.01, 10)
    resultado = img.copy()
    if corners is not None:
        for corner in corners:
            x, y = corner.ravel()
            cv2.circle(resultado, (int(x), int(y)), 5, (0, 255, 0), -1)
    return resultado

def aplicar_sepia(img):
    kernel = np.array([[0.272, 0.534, 0.131],
                       [0.349, 0.686, 0.168],
                       [0.393, 0.769, 0.189]])
    sepia = cv2.transform(img, kernel)
    return np.clip(sepia, 0, 255).astype(np.uint8)

def rotar(img):
    (h, w) = img.shape[:2]
    M = cv2.getRotationMatrix2D((w // 2, h // 2), 45, 1)
    return cv2.warpAffine(img, M, (w, h))

def caricatura(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    blur = cv2.medianBlur(gray, 7)
    edges = cv2.adaptiveThreshold(blur, 255, cv2.ADAPTIVE_THRESH_MEAN_C,
                                  cv2.THRESH_BINARY, 9, 10)
    color = cv2.bilateralFilter(img, 9, 250, 250)
    return cv2.bitwise_and(color, color, mask=edges)

def filtros():
    return [
        ("Original", lambda img: img),
        ("Escala de grises", lambda img: cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)),
        ("Binarizacion Otsu", lambda img: cv2.threshold(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)[1]),
        ("Binarizacion adaptativa", lambda img: cv2.adaptiveThreshold(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), 255, cv2.ADAPTIVE_THRESH_GAUSSIAN_C, cv2.THRESH_BINARY, 11, 2)),
        ("Desenfoque gaussiano", lambda img: cv2.GaussianBlur(img, (5,5), 0)),
        ("Filtro Canny", lambda img: cv2.Canny(img, 100, 200)),
        ("Filtro Sobel", lambda img: cv2.Sobel(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY), cv2.CV_64F, 1, 0, ksize=5)),
        ("Deteccion esquinas Harris", deteccion_harris),
        ("Deteccion esquinas Shi-Tomasi", deteccion_shitomasi),
        ("Filtro Sepia", aplicar_sepia),
        ("Filtro negativo", lambda img: cv2.bitwise_not(img)),
        ("Filtro espejo horizontal", lambda img: cv2.flip(img, 1)),
        ("Ecualizacion histograma", lambda img: cv2.equalizeHist(cv2.cvtColor(img, cv2.COLOR_BGR2GRAY))),
        ("Erosion", lambda img: cv2.erode(img, np.ones((5,5), np.uint8), iterations=1)),
        ("Dilatacion", lambda img: cv2.dilate(img, np.ones((5,5), np.uint8), iterations=1)),
        ("Rotacion 45 grados", rotar),
        ("Escalado 50%", lambda img: cv2.resize(img, None, fx=0.5, fy=0.5)),
        ("Filtro pixelacion", lambda img: cv2.resize(cv2.resize(img, (img.shape[1]//10, img.shape[0]//10)), img.shape[1::-1], interpolation=cv2.INTER_NEAREST)),
        ("Filtro dibujo lapiz", lambda img: cv2.pencilSketch(img, sigma_s=60, sigma_r=0.07, shade_factor=0.05)[0]),
        ("Filtro caricatura", caricatura),
    ]

def procesar_imagen(path):
    img = cv2.imread(path)
    if img is None:
        messagebox.showerror("Error", "No se pudo cargar la imagen.")
        return
    for i, (nombre, func) in enumerate(filtros()):
        try:
            resultado = func(img)
            if len(resultado.shape) == 2:
                if resultado.dtype != np.uint8:
                    resultado = cv2.convertScaleAbs(resultado)
                resultado = cv2.cvtColor(resultado, cv2.COLOR_GRAY2BGR)
        except:
            resultado = img
        cv2.putText(resultado, f"Filtro: {nombre}", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
        cv2.imshow("Imagen procesada", resultado)
        key = cv2.waitKey(0)
        if key == ord('s'):
            cv2.imwrite(f"imagen_filtrada_{i+1}_{nombre.replace(' ', '_')}.jpg", resultado)
        elif key == 27:
            break
    cv2.destroyAllWindows()

def procesar_video(path):
    filtros_list = filtros()
    idx = 0
    cap = cv2.VideoCapture(path)

    if not cap.isOpened():
        messagebox.showerror("Error", "No se pudo abrir el video.")
        return

    while True:
        ret, frame = cap.read()
        if not ret:
            cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
            continue

        nombre, func = filtros_list[idx]
        try:
            resultado = func(frame)
            if len(resultado.shape) == 2:
                if resultado.dtype != np.uint8:
                    resultado = cv2.convertScaleAbs(resultado)
                resultado = cv2.cvtColor(resultado, cv2.COLOR_GRAY2BGR)
        except:
            resultado = frame

        cv2.putText(resultado, f"{idx+1}/{len(filtros_list)} - {nombre}", (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
        cv2.imshow("Video procesado", resultado)

        key = cv2.waitKey(1) & 0xFF
        if key == 27:
            break
        elif key == ord('d'):
            idx = (idx + 1) % len(filtros_list)
        elif key == ord('a'):
            idx = (idx - 1 + len(filtros_list)) % len(filtros_list)

    cap.release()
    cv2.destroyAllWindows()

def usar_camara():
    cap = cv2.VideoCapture(0)
    filtros_list = filtros()
    idx = 0
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        try:
            resultado = filtros_list[idx][1](frame)
            if len(resultado.shape) == 2:
                if resultado.dtype != np.uint8:
                    resultado = cv2.convertScaleAbs(resultado)
                resultado = cv2.cvtColor(resultado, cv2.COLOR_GRAY2BGR)
        except:
            resultado = frame
        cv2.putText(resultado, f"{idx+1}/{len(filtros_list)} - {filtros_list[idx][0]}", (10, 25),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2)
        cv2.imshow("Cámara", resultado)
        key = cv2.waitKey(30) & 0xFF
        if key == 27:
            break
        elif key == ord('d'):
            idx = (idx + 1) % len(filtros_list)
        elif key == ord('a'):
            idx = (idx - 1 + len(filtros_list)) % len(filtros_list)
        elif key == ord('s'):
            nombre_archivo = f"captura_camara_{idx+1}_{filtros_list[idx][0].replace(' ', '_')}.jpg"
            cv2.imwrite(nombre_archivo, resultado)
    cap.release()
    cv2.destroyAllWindows()

def gui():
    def abrir_imagen():
        path = filedialog.askopenfilename(filetypes=[("Imágenes", "*.jpg *.png *.jpeg *.bmp")])
        if path:
            threading.Thread(target=procesar_imagen, args=(path,)).start()

    def abrir_video():
        path = filedialog.askopenfilename(filetypes=[("Videos", "*.mp4 *.avi *.mov *.mkv")])
        if path:
            threading.Thread(target=procesar_video, args=(path,)).start()

    def iniciar_camara():
        threading.Thread(target=usar_camara).start()

    root = tk.Tk()
    root.title("Procesador de Imágenes y Video")
    root.geometry("400x300")
    tk.Label(root, text="Seleccione una opción:", font=("Arial", 14)).pack(pady=15)

    tk.Button(root, text="Usar cámara en vivo", command=iniciar_camara, width=30, height=2).pack(pady=5)
    tk.Button(root, text="Procesar imagen y guardar", command=abrir_imagen, width=30, height=2).pack(pady=5)
    tk.Button(root, text="Procesar video y cambiar filtro", command=abrir_video, width=30, height=2).pack(pady=5)
    tk.Button(root, text="Salir", command=root.quit, bg="red", fg="white", width=20).pack(pady=20)

    root.mainloop()

if __name__ == "__main__":
    gui()