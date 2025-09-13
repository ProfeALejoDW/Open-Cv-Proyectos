import cv2
import numpy as np

# Iniciar la cámara
camara = cv2.VideoCapture(0)

while True:
    ret, frame = camara.read()
    if not ret:
        break

    # Convertimos el frame a HSV
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Rango de rojo en HSV (dos rangos por cómo se representa el rojo en HSV)
    rojo_bajo1 = np.array([0, 100, 100])
    rojo_alto1 = np.array([10, 255, 255])
    rojo_bajo2 = np.array([160, 100, 100])
    rojo_alto2 = np.array([179, 255, 255])

    # Rango de verde en HSV
    verde_bajo = np.array([35, 100, 100])
    verde_alto = np.array([85, 255, 255])

    # Máscaras
    mascara_rojo1 = cv2.inRange(hsv, rojo_bajo1, rojo_alto1)
    mascara_rojo2 = cv2.inRange(hsv, rojo_bajo2, rojo_alto2)
    mascara_rojo = cv2.bitwise_or(mascara_rojo1, mascara_rojo2)

    mascara_verde = cv2.inRange(hsv, verde_bajo, verde_alto)

    # Máscara combinada (opcional para mostrar ambos)
    mascara_combinada = cv2.bitwise_or(mascara_rojo, mascara_verde)

    # Resultado visual
    resultado = cv2.bitwise_and(frame, frame, mask=mascara_combinada)

    # Detectar contornos para rojo
    contornos_rojo, _ = cv2.findContours(mascara_rojo, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contorno in contornos_rojo:
        area = cv2.contourArea(contorno)
        if area > 500:
            x, y, w, h = cv2.boundingRect(contorno)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)
            cv2.putText(frame, "Objeto rojo", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 0, 255), 2)

    # Detectar contornos para verde
    contornos_verde, _ = cv2.findContours(mascara_verde, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    for contorno in contornos_verde:
        area = cv2.contourArea(contorno)
        if area > 500:
            x, y, w, h = cv2.boundingRect(contorno)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)
            cv2.putText(frame, "Objeto verde", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    # Mostrar resultados
    cv2.imshow("Camara", frame)
    cv2.imshow("Detección de colores", resultado)

    if cv2.waitKey(1) & 0xFF == ord('p'):
        break

camara.release()
cv2.destroyAllWindows()
