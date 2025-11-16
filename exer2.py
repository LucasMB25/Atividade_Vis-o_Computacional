import cv2

cap = cv2.VideoCapture("escalator.mp4")

ok, frame = cap.read() # Lê um frame

frame = cv2.resize(frame, (1100, 720)) # Muda o tamanho do frame para 1100x720 pixels

print("Novo tamanho:", frame.shape)# Mostra o novo tamanho

cap.release()

#Resumo: Abre um vídeo, pega um frame e muda o tamanho dele