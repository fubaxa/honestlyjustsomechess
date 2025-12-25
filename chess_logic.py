import chess

board = chess.Board()

# Ścieżka do pliku wykonywalnego Stockfish
STOCKFISH_PATH = "stockfish.exe"

# Inicjalizacja silnika Stockfish
engine = chess.engine.SimpleEngine.popen_uci(STOCKFISH_PATH)

def get_board():
    fen_full = board.fen()

    fen_board = fen_full.split(" ")[0]

    for i in range(1, 9):
        fen_board = fen_board.replace(str(i), "1" * i)

    get_board = fen_board.split("/")

    return get_board


def get_legal_moves(piece):
    row, col = piece
    piece = board.piece_at(chess.square(col, 7 - row))

    if piece is None:
        return []

    legal_moves = []
    for move in board.legal_moves:
        if move.from_square == chess.square(col, 7 - row):
            legal_moves.append(
                {
                    "row": 7 - move.to_square // 8,
                    "col": move.to_square % 8,
                    "capture": board.is_capture(move),
                }
            )

    return legal_moves


def move_piece(piece, move):
    row, col = piece
    new_row, new_col = move

    move = chess.Move(chess.square(col, 7 - row), chess.square(new_col, 7 - new_row))

    # Sprawdzenie, czy pionek dotarł do ostatniego rzędu
    if board.piece_at(chess.square(col, 7 - row)).piece_type == chess.PAWN:
        if new_row == 0 or new_row == 7:
            move.promotion = chess.QUEEN

    board.push(move)



def get_best_move():
    result = engine.play(board, chess.engine.Limit(time=2.0))
    return result.move