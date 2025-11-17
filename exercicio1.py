import cv2

cap = cv2.VideoCapture("escalator.mp4") #Carrega o arquivo de video 
ok, frame = cap.read() #Lê o arquivo de video
print("Frame lido com sucesso?", ok) #Verifica se o frame foi carregado com sucesso

cap.release()

#Ao executar o código ele tenta carregar o video
# Se não carregar aparece false
# Se carregar aparece True