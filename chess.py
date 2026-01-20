# --- Mate en 1: posición ---
# Blancas: K g1, Q h5, B c4
# Negras:  k e8, p f7, p g7
# Solución: h5f7 (Qxf7#)

board = {
    "g1": "K",
    "h5": "Q",
    "c4": "B",
    "e8": "k",
    "f7": "p",
    "g7": "p",
}

files = "abcdefgh"
ranks = "87654321"

def print_board(board_dict):
    print("  " + " ".join(files))
    for r in ranks:
        row = []
        for f in files:
            sq = f + r
            row.append(board_dict.get(sq, "."))
        print(r + " " + " ".join(row))
    print()

def guess_the_move():
    print("Mate in 1. Enter your move as: fromSquare + toSquare (example: h5f7)")
    print_board(board)

    user_move = input("Your move: ").strip().lower()

    # Esperamos exactamente "h5f7"
    if user_move == "h5f7":
        print("\nCorrect! Qxf7# (mate).")
    else:
        print("\nNot quite. Try again! Hint: The queen has a forcing move.")

guess_the_move()