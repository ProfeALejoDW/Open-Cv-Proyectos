import cv2
import numpy as np
import random

# Iniciar Cámara
camara = cv2.VideoCapture(0)

# Forzar la resolución de la cámara
camara.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
camara.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

# Crear una ventana
cv2.namedWindow('JO', cv2.WINDOW_NORMAL)
cv2.resizeWindow('JO', 1200, 720)

# Configuración del color rojo en HSV
rojo_bajo1 = np.array([0, 100, 100])
rojo_alto1 = np.array([10, 255, 255])
rojo_bajo2 = np.array([160, 100, 100])
rojo_alto2 = np.array([179, 255, 255])

# Objetos para ser atrapados
objeto1_x = random.randint(100, 1180)
objeto1_y = random.randint(100, 620)

objeto2_x = random.randint(100, 1180)
objeto2_y = random.randint(100, 620)

# Puntaje
puntos = 0

# Loop principal
while True:
    ret, frame = camara.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)  # Efecto espejo
    hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

    # Máscaras para detectar rojo
    mascara_rojo1 = cv2.inRange(hsv, rojo_bajo1, rojo_alto1)
    mascara_rojo2 = cv2.inRange(hsv, rojo_bajo2, rojo_alto2)
    mascara_rojo = cv2.bitwise_or(mascara_rojo1, mascara_rojo2)

    contornos_rojo, _ = cv2.findContours(mascara_rojo, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    # Dibujar objetos
    cv2.circle(frame, (objeto1_x, objeto1_y), 30, (186, 151, 240), -1)  # Círculo
    cv2.rectangle(frame, (objeto2_x, objeto2_y), (objeto2_x+60, objeto2_y+40), (100, 255, 100), -1)  # Rectángulo

    # Mostrar puntaje
    cv2.putText(frame, f"Puntaje: {puntos}", (10, 40), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 255, 255), 2)

    for contorno in contornos_rojo:
        area = cv2.contourArea(contorno)
        if area > 1000:
            x, y, w, h = cv2.boundingRect(contorno)
            cx = x + w // 2
            cy = y + h // 2
            cv2.circle(frame, (cx, cy), 10, (240, 174, 112), -1)

            # Colisión con objeto 1 (círculo)
            distancia1 = np.sqrt((cx - objeto1_x) ** 2 + (cy - objeto1_y) ** 2)
            if distancia1 < 40:
                puntos += 1
                objeto1_x = random.randint(100, 1180)
                objeto1_y = random.randint(100, 620)

            # Colisión con objeto 2 (rectángulo)
            if objeto2_x <= cx <= objeto2_x + 60 and objeto2_y <= cy <= objeto2_y + 40:
                puntos += 1
                objeto2_x = random.randint(100, 1180)
                objeto2_y = random.randint(100, 620)

    # Mostrar ventana
    cv2.imshow("Juego atrapa el objeto", frame)

    if cv2.waitKey(1) & 0xFF == ord('k'):
        break

camara.release()
cv2.destroyAllWindows()





















