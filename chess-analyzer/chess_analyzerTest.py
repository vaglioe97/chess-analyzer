class ChessAnalyzer:
    def __init__(self):
        self.pieces_value = {
        "P":1,
        "N":3,
        "B":3,
        "R":5,
        "Q":9,
        "K":0
        }

        self.valid_colors = {"w", "b"}
        self.valid_pieces = set(self.pieces_value.keys())
        self.reset()

    def reset(self):
        self.counts = {
        "w": {"P":0,"N":0 ,"B":0,"R":0,"Q":0,"K":0 },
        "b": {"P":0,"N":0 ,"B":0,"R":0,"Q":0,"K":0 },
        }

        self.material = {"w": 0, "b": 0}
        self.skipped = []


    def analyze(self, board):
        self.reset()
        for token in board:
            token = token.strip()

            if len(token) != 2:
                self.skipped.append(token)
                continue

            color = token[0]
            piece = token[1]

            if color not in self.valid_colors or piece not in self.valid_pieces:
                self.skipped.append(token)
                continue

            self.counts[color][piece] += 1
            self.material[color] += self.pieces_value[piece]


    def report(self):
        piece_names={
            "P":"Pawns",
            "N":"Knights",
            "B":"Bishops",
            "R":"Rooks",
            "Q":"Queens",
            "K":"King"
        }
        
        order = ["P","N","B","R","Q","K"]

        for color in ["w", "b"]:
            color_name = "White" if color == "w" else "Black"
            print(f"{color_name}:")

            for piece in order:
                print(f" {piece_names[piece]}: {self.counts[color][piece]}")

            print(f"Total material: {self.material[color]}")
            print()
        
        diff = self.material["w"] - self.material["b"]
        if diff > 0:
            print(f"White is ahead by {diff} points")
        elif diff < 0:
            print(f"Black is ahead by {-diff} points.")
        else:
            print("Material is equal.")

        if self.skipped:
            print("\nSkipped invalid tokens:", self.skipped)

def parse_input_to_board(user_input: str):


    return user_input.split()  
analyzer = ChessAnalyzer()

print("Enter pieces separated by spaces (example: wK wQ bR). Type 'exit' to quit.\n")

while True:
    user_input = input("Board: ").strip()
    if user_input.lower() in ("exit", "quit"):
        print("Bye!")
        break    
    board = parse_input_to_board(user_input)
    

    analyzer.analyze(board)
    analyzer.report()
    print("-"*40)
