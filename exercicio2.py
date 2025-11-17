import cv2

cap = cv2.VideoCapture("escalator.mp4") #Carrega o arquivo de video
ok, frame = cap.read() # Lê o arquivo de video

frame = cv2.resize(frame, (1100, 720)) # Define um novo tamanho para o frame
print("Novo tamanho:", frame.shape) # Printa o novo tamanho do frame

cap.release()