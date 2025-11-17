import cv2

frame = cv2.imread("fla.jpg") #Carrega a imagem

ix, iy = 200, 150 # Coordenadas iniciais do retângulo
fx, fy = 400, 300 # Coordenadas finais do retângulo

cv2.rectangle(frame, (ix, iy), (fx, fy), (0,255,0), 2)# Desenha o retângulo na imagem

cv2.imshow("ROI desenhada", frame)# Exibe a imagem com o retângulo desenhado
cv2.waitKey(0)# Espera até que uma tecla seja pressionada
cv2.destroyAllWindows()# Fecha as janelas