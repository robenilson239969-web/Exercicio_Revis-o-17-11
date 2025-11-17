import cv2

cap = cv2.VideoCapture("escalator.mp4") #Carrega o arquivo de video 
fgbg = cv2.createBackgroundSubtractorMOG2() # Cria o subtratot de fundo MOG2

while True:
    ok, frame = cap.read() # lê o arquivo de video
    if not ok:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY) # Muda a cor do video para cinza
    mask = fgbg.apply(gray) # Aplica o subtrator de fundo para onter a máscara

    cv2.imshow("Mask", mask) # Exibe a máscara

    if cv2.waitKey(30) == 27:
        break

cap.release() # destroi o objeto 
cv2.destroyAllWindows() # Fecha as janelas
