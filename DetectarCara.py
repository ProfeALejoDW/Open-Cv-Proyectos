import cv2
import time

# llama al codigo prediseñado 
detector_camara = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

# iniciar la camara 
camara = cv2.VideoCapture(0)

foto_guardada = False

while True:
    ret, frame = camara.read()
    if not ret:
        break
    
    # primero volver gris la imagen 
    gris =  cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # detector de caras 
    caras = detector_camara.detectMultiScale(gris, scaleFactor=1.1 , minNeighbors=5)
    
    # cuadrado que detecta 
    for (x,y,w,h) in caras:
        cv2.rectangle ( frame, (x,y),(x+w,y+h), (255,0,0),2)

        cv2.putText(frame, " --Cara detectada--", (x,y-10), cv2.FONT_HERSHEY_SCRIPT_SIMPLEX, 0.8 , (255,255,255),2)
        
    cv2.imshow (" Detector de Caras", frame)
    # para tomar la foto 
    
    if not foto_guardada:
            cv2.imwrite('foto.jpg', frame)
            print ( " se tomo la foto ")
            foto_guardada = True
       
           
    if  cv2.waitKey(1) & 0xFF == ord('k'):
        break
    
camara.release()
cv2.destroyAllWindows()
 