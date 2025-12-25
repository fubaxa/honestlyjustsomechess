import pygame
import chess_logic
import sys
import time

# Inicjalizacja Pygame
pygame.init()

# Okno gry
screen = pygame.display.set_mode((960, 960))

# Ładowanie obrazów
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

# Ładowanie obrazów dla legalnych ruchów
move_image = pygame.image.load("images/moveind.png")
capture_image = pygame.image.load("images/takeind.png")
move_image = pygame.transform.scale(move_image, (120, 120))
capture_image = pygame.transform.scale(capture_image, (120, 120))


# Tworzenie szachownicy
def draw_board():
    colors = [pygame.Color(70, 70, 70), pygame.Color("dark cyan")]
    for row in range(8):
        for col in range(8):
            color = colors[(row + col) % 2]
            pygame.draw.rect(screen, color, pygame.Rect(col * 120, row * 120, 120, 120))


# Rysowanie figur
def draw_pieces(board):
    for row in range(8):
        for col in range(8):
            piece = board[row][col]
            if piece == "1":
                continue
            elif piece != ".":
                screen.blit(
                    piece_images[piece], pygame.Rect(col * 120, row * 120, 120, 120)
                )


# Rysowanie legalnych ruchów
def draw_legal_moves(legal_moves):
    for move in legal_moves:
        if move["capture"]:
            screen.blit(
                capture_image,
                pygame.Rect(move["col"] * 120, move["row"] * 120, 120, 120),
            )
        else:
            screen.blit(
                move_image, pygame.Rect(move["col"] * 120, move["row"] * 120, 120, 120)
            )


def is_checkmate():
    if chess_logic.board.is_checkmate():
        font = pygame.font.Font(None, 74)
        text = font.render("Checkmate!", True, pygame.Color("white"))
        text_rect = text.get_rect(center=(960 // 2, 960 // 2))
        screen.blit(text, text_rect)


def is_check():
    if chess_logic.board.is_check():
        king_position = chess_logic.board.king(chess_logic.board.turn)
        king_row, king_col = divmod(king_position, 8)
        pygame.draw.rect(
            screen,
            pygame.Color("red"),
            pygame.Rect(king_col * 120, (7 - king_row) * 120, 120, 120)
        )


running = True
selected_piece = None
legal_moves = []
board = chess_logic.get_board()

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
            if selected_piece:
                if (row, col) in [(move["row"], move["col"]) for move in legal_moves]:
                    chess_logic.move_piece(selected_piece, (row, col))
                    board = chess_logic.get_board()
                selected_piece = None
                legal_moves = []
            else:
                piece = board[row][col]
                if piece != "1" and piece != ".":
                    selected_piece = (row, col)
                    legal_moves = chess_logic.get_legal_moves(selected_piece)

    draw_board()
    is_check()
    draw_pieces(board)
    if selected_piece:
        draw_legal_moves(legal_moves)
    is_checkmate()
    pygame.display.flip()

pygame.quit()
sys.exit()
