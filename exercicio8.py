import cv2  #  Importa a biblioteca OpenCV

img = cv2.imread("fla.jpg", 0) # Lê a imagem em escala de cinza

imgTh = cv2.adaptiveThreshold( # Aplica o limiar adaptativo'
    img,
    255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C, # Usa o método Gaussiano
    cv2.THRESH_BINARY_INV, # Usa o tipo de limiar binário invertido
    11,
    12
)

cv2.imshow("Threshold", imgTh) # Exibe a imagem resultante
cv2.waitKey(0) # Espera por uma tecla ser pressionada
