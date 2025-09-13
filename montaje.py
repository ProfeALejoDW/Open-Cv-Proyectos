import cv2
import numpy as np 

detector_camara = cv2.CascadeClassifier('haarcascade_frontalface_default.xml')

emoji = cv2.imread('som.png', cv2.IMREAD_UNCHANGED)

camara = cv2.VideoCapture(0)



def agregar_emoji ( fondo, som_png, x,y,w,h):
    emoji_cambio = cv2.resize(som_png, ( w,h))
    
    emoji_rgb = emoji_cambio [:, :,:3]
    alpha = emoji_cambio[:, :, 3]/255.0
    
    for c in range(3):
        fondo[y:y+h ,  x:x+w , c ] = ( 1- alpha)* fondo [y:y+h ,  x:x+w ,c] + alpha * emoji_rgb[:, :,c]
        

while True:
    ret, frame = camara.read()
    
    if not ret:
        break
    
    gris = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    caras = detector_camara.detectMultiScale(gris, scaleFactor=1.1 , minNeighbors=5)
    
    
    for (x, y, w, h ) in caras:
        agregar_emoji(frame,emoji,x,y-10,w,h)
        
        
    texto = f" Cara detectada: {len(caras)}"
    
    cv2.putText ( frame, texto, ( 10,40), cv2.FONT_HERSHEY_SIMPLEX,1,(50,255,50),2)
    cv2.imshow( " Montaje de Emoji", frame)
    
    if cv2.waitKey(1) & 0xFF  == ord ('w'):
        break
    
    
print ( texto)
camara.release()
cv2.destroyAllWindows()             