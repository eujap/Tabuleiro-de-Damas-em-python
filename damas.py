import cv2
import numpy as np

# Configurações do tabuleiro
board_size = 8  # 8x8
square_size = 80  # pixels por quadrado
piece_radius = square_size // 3

# Dimensões da imagem
img_size = board_size * square_size
board = np.ones((img_size, img_size, 3), dtype=np.uint8) * 255  # fundo branco

# Cores
white = (255, 255, 255)
black = (0, 0, 0)
red = (0, 0, 255)  
blue = (255, 0, 0) 

# Desenha o tabuleiro
for row in range(board_size):
    for col in range(board_size):
        # Alterna cor dos quadrados
        if (row + col) % 2 == 0:
            color = white
        else:
            color = black
        cv2.rectangle(board,
                      (col * square_size, row * square_size),
                      ((col + 1) * square_size, (row + 1) * square_size),
                      color, -1)

# Adiciona peças nas 3 primeiras e 3 últimas linhas
for row in range(board_size):
    for col in range(board_size):
        if (row + col) % 2 != 0:  # apenas quadrados pretos
            center = (col * square_size + square_size // 2,
                      row * square_size + square_size // 2)
            if row < 3:
                cv2.circle(board, center, piece_radius, blue, -1)  
            elif row > 4:
                cv2.circle(board, center, piece_radius, red, -1)   

# Mostra o resultado
cv2.imshow("Tabuleiro de Damas", board)
cv2.waitKey(0)
cv2.destroyAllWindows()
