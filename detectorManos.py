import cv2
import numpy as np

# Configuracion de Camara 
camara = cv2.VideoCapture(0)
camara.set( cv2.CAP_PROP_FRAME_WIDTH, 1280)
camara.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

cv2.namedWindow('Dm', cv2.WINDOW_NORMAL)
cv2.resizeWindow('Dm',1280,720)

while True:
    ret, frame = camara.read()
    if not ret:
        break
    
    frame = cv2.flip (frame,1)
    frame_blur = cv2.GaussianBlur ( frame,(15,15),0)
    
    # convertir a formato HSV
    
    hsv= cv2.cvtColor(frame_blur, cv2.COLOR_BGR2HSV)

    # configurar para color piel 
    
    piel_baja = np.array([0,20,70], dtype=np.uint8)
    piel_alta = np.array([20,255,255],dtype=np.uint8)

    # crear mascara 
    
    mascara = cv2.inRange(hsv, piel_baja, piel_alta)
    
    # aplicar morfologia para limpiar 
    kernel = np.ones((5,5), np.uint8)
    mascara = cv2.dilate( mascara, kernel, iterations=2)
    nascara = cv2.GaussianBlur(mascara, ( 5,5),0)
    
    # encontrar el contorno 
    
    contornos,_= cv2.findContours( mascara,cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    if contornos:
        # toca confirarar para cualquier tipo de mano generica pequeña mediana grande 
         
        contorno_max = max (contornos, key= cv2.contourArea)
        
        if cv2.contourArea ( contorno_max) > 10000:
            cv2.drawContours(frame , [contorno_max] , -1,(0,0,255),2)
            
            # configurar los puntos centrales de la mano 
            
            M = cv2.moments(contorno_max)
            
            if M['m00'] !=0:
                cx= int(M['m10'] / M['m00'])
                cy= int(M['m01'] / M['m00'])
                cv2.circle( frame , (cx,cy),10 , (0,255,0),-1)
                cv2.putText(frame, " Mano Activa", (cx-50 , cy-20), 
                            cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255,0,0),2)

    cv2.imshow(" Detector Manos", frame)

    if cv2.waitKey(1) & 0xFF == ord('k'):
        break


camara.release()
cv2.destroyAllWindows()
   

    
    



