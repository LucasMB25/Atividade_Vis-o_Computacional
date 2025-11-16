import cv2

# Carrega a imagem em tons de cinza (0 = grayscale)
img = cv2.imread("frame_teste.jpeg", 0)

# Aplica threshold adaptativo (binariza a imagem de forma inteligente)
imgTh = cv2.adaptiveThreshold(
    img,                                    # Imagem original
    255,                                    # Valor máximo (branco)
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,         # Método gaussiano
    cv2.THRESH_BINARY_INV,                  # Inverte (fundo branco vira preto)
    11,                                     # Tamanho da área analisada
    12                                      # Constante subtraída
)

# Mostra o resultado
cv2.imshow("Threshold", imgTh)
cv2.waitKey(0)

#Resumo: Transforma a imagem em preto e branco de forma inteligente (bom para imagens com luz irregular)