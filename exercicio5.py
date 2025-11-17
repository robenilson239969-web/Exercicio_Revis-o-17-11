import cv2
import numpy as np # Importa a biblioteca numpy

cap = cv2.VideoCapture("escalator.mp4") #Carrega o arquivo de video
fgbg = cv2.createBackgroundSubtractorMOG2()#  Cria o subtratot de fundo MOG2
kernel = np.ones((5,5), np.uint8)# Cria um kernel 5x5 de uns para a operação morfológica

while True:
    ok, frame = cap.read()# lê o arquivo de video
    if not ok:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)# Muda a cor do video para cinza
    mask = fgbg.apply(gray)# Aplica o subtrator de fundo para onter a máscara

    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)# Aplica a operação morfológica CLOSE para remover pequenos buracos na máscara

    cv2.imshow("CLOSE aplicado", mask)# Exibe a máscara com a operação morfológica aplicada

    if cv2.waitKey(30) == 27:# Sai do loop se a tecla 'ESC' for pressionada
        break

cap.release()# destroi o objeto
cv2.destroyAllWindows()# Fecha as janelas
