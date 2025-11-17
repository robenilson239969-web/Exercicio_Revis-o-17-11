import cv2 # importa a biblioteca opencv
import numpy as np # importa a biblioteca numpy

brancos = 4500 # número de pixels brancos na máscara
contador = 0 # contador de frames com mais de 4000 pixels brancos

if brancos > 4000: # verifica se o número de pixels brancos é maior que 4000
    contador += 1 # incrementa o contador

print("Contador:", contador) # exibe o valor do contador