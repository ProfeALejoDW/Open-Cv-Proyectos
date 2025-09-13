import cv2


imagen = cv2.imread(r'C:\Users\ASUS\Desktop\ocv\c.jpg')

if imagen is None:
    print("ERROR")
else:
    imagen_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    
    bordes = cv2.Canny (imagen_gris, 100, 200)
    
    cv2.imshow ( " Imagen", imagen)
    cv2.imshow ( " Efecto Canny", bordes)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
    