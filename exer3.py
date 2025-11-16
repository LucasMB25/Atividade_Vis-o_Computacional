import cv2

cap = cv2.VideoCapture("escalator.mp4")

fgbg = cv2.createBackgroundSubtractorMOG2() # Cria um detector que separa o fundo das pessoas

# Loop para processar todos os frames
while True:
    ok, frame = cap.read()
    if not ok:  # Se não conseguir ler, para
        break
    
    # Converte para tons de cinza
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Separa o que está se movendo (pessoas) do fundo
    mask = fgbg.apply(gray)
    
    # Mostra a máscara (branco = movimento, preto = fundo)
    cv2.imshow("Mask", mask)
    
    # Pressione ESC (tecla 27) para sair
    if cv2.waitKey(30) == 27:
        break

cap.release()
cv2.destroyAllWindows()

# Resumo: Mostra apenas o que está se movendo no vídeo (pessoas)