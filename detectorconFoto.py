import cv2
import time

# carga el codigo para el detector de camara  
detectar_camara = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")

# iniciar camara 
camara = cv2.VideoCapture(0)

# guardar la foto 
foto_guardada = False

while True:
    ret, frame = camara.read()
    if not ret:
        break
    
    # transformar la imagen a escala grises 
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # detectar las caras 
    caras = detectar_camara.detectMultiScale(gris, scaleFactor=1.1 , minNeighbors=5)
    
    for (x,y,w,h) in caras:
        cv2.rectangle( frame, (x,y) , ( x+w , y+h), (0,255,0),2 )
        
        # codigo para capturar la imagen 
        if not foto_guardada:
            cv2.imwrite('foto.jpg', frame)
            print ( " se tomo la foto ")
            foto_guardada = True
            
            
cv2.imshow( " Captura de foto" , frame)




camara.release()
cv2.destroyAllWindows()
            