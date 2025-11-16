import cv2
import numpy as np

# Simula a quantidade de pixels brancos encontrados
brancos = 4500

# Inicia o contador
contador = 0

# Se tiver mais de 4000 pixels brancos, conta como 1 pessoa
if brancos > 4000:
    contador += 1

print("Contador:", contador)

#Resumo: Conta uma pessoa se aparecer muitos pixels brancos (mais de 4000)
