import cv2

cap = cv2.VideoCapture("escalator.mp4")
ok, frame = cap.read() # Lê o primeiro frame do vídeo

print("Frame lido com sucesso?", ok)

cap.release() # Fecha o vídeo

#Resumo: Abre um vídeo e lê apenas o primeiro quadro dele