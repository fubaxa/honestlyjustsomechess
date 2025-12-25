import pygame
import chess_logic
import sys

# Inicjalizacja Pygame
pygame.init()

# Okno gry
screen = pygame.display.set_mode((960, 960))


# Tworzenie szachownicy
def draw_board():
    colors = [pygame.Color(70, 70, 70), pygame.Color("dark cyan")]
    for row in range(8):
        for col in range(8):
            color = colors[(row + col) % 2]
            pygame.draw.rect(screen, color, pygame.Rect(col * 120, row * 120, 120, 120))


# Rysowanie figur
def draw_pieces(board):
    piece_images = {
        "p": pygame.image.load("images/pb.png"),
        "r": pygame.image.load("images/rb.png"),
        "n": pygame.image.load("images/nb.png"),
        "b": pygame.image.load("images/bb.png"),
        "q": pygame.image.load("images/qb.png"),
        "k": pygame.image.load("images/kb.png"),
        "P": pygame.image.load("images/pw.png"),
        "R": pygame.image.load("images/rw.png"),
        "N": pygame.image.load("images/nw.png"),
        "B": pygame.image.load("images/bw.png"),
        "Q": pygame.image.load("images/qw.png"),
        "K": pygame.image.load("images/kw.png"),
    }

    for key in piece_images:
        piece_images[key] = pygame.transform.scale(piece_images[key], (120, 120))

    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece == "1":
                continue
            elif piece != ".":
                screen.blit(
                    piece_images[piece], pygame.Rect(col * 120, row * 120, 120, 120)
                )


running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False
        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_ESCAPE:
                running = False
        if event.type == pygame.MOUSEBUTTONDOWN:
            pos = pygame.mouse.get_pos()
            col, row = pos[0] // 120, pos[1] // 120
            print(row, col)
    draw_board()
    board = (
        chess_logic.get_board()
    )  # Zakładam, że ta funkcja zwraca aktualny stan szachownicy
    draw_pieces(board)
    pygame.display.flip()

pygame.quit()
sys.exit()
