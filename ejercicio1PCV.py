import cv2

# vincule la imagen 
imagen = cv2.imread(r'C:\Users\ASUS\Desktop\ocv\a.jpg')

if imagen is None:
    print("  NO se puede cargar la imagen ")
else:
    
    # Tono GRIS 
    image_gris = cv2.cvtColor(imagen, cv2.COLOR_BGR2GRAY)
    
    
    
    cv2.imshow(" Paisaje ", imagen)
    cv2.imshow(" Paisaje Gris", image_gris )
    
               
    cv2.waitKey(0)
    cv2.destroyAllWindows()