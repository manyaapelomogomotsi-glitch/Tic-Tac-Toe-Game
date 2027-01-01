import random

# Player class to hold name, symbol, and if it's a computer
class Player:
    def __init__(self, name, symbol, is_computer=False):
        self.name = name
        self.symbol = symbol
        self.is_computer = is_computer

# Board class to manage the Tic Tac Toe grid
class Board:
    def __init__(self):
        self.grid = [[" " for _ in range(3)] for _ in range(3)]

    def display_board(self):
        print("\n   1   2   3")
        for i in range(3):
            row = self.grid[i]
            print(f"{chr(65 + i)}  {row[0]} | {row[1]} | {row[2]}")
            if i < 2:
                print("  ---+---+---")
        print()

    def make_move(self, position, symbol):
        row, col = self.get_position_indices(position)
        if row is not None and self.grid[row][col] == " ":
            self.grid[row][col] = symbol
            return True
        return False

    def get_position_indices(self, pos):
        if len(pos) != 2:
            return None, None
        row = pos[0].upper()
        col = pos[1]
        if row in "ABC" and col in "123":
            return ord(row) - 65, int(col) - 1
        return None, None

    def check_win(self, symbol):
        g = self.grid
        # Check rows and columns
        for i in range(3):
            if all([g[i][j] == symbol for j in range(3)]) or all([g[j][i] == symbol for j in range(3)]):
                return True
        # Check diagonals
        if g[0][0] == g[1][1] == g[2][2] == symbol:
            return True
        if g[0][2] == g[1][1] == g[2][0] == symbol:
            return True
        return False

    def is_full(self):
        for row in self.grid:
            if " " in row:
                return False
        return True

    def get_empty_positions(self):
        positions = []
        for i in range(3):
            for j in range(3):
                if self.grid[i][j] == " ":
                    positions.append(f"{chr(65 + i)}{j + 1}")
        return positions

    def reset_board(self):
        self.grid = [[" " for _ in range(3)] for _ in range(3)]

# Main Game class
class TicTacToeGame:
    def __init__(self):
        self.board = Board()
        self.player1 = None
        self.player2 = None
        self.scores = {"X": 0, "O": 0, "Draws": 0}

    def setup(self):
        print("Welcome to Tic Tac Toe!")
        print("Choose game mode:")
        print("1 - Player vs Player")
        print("2 - Player vs Computer")

        while True:
            choice = input("Enter 1 or 2: ").strip()
            if choice in ("1", "2"):
                break
            print("Invalid input. Try again.")

        name1 = input("Enter name for Player 1 (X): ")
        self.player1 = Player(name1, "X")

        if choice == "1":
            name2 = input("Enter name for Player 2 (O): ")
            self.player2 = Player(name2, "O")
        else:
            self.player2 = Player("Computer", "O", is_computer=True)

    def play(self):
        self.setup()

        while True:
            self.board.reset_board()
            self.play_round()
            self.show_scores()
            again = input("Do you want to play again? (y/n): ").lower()
            if again != "y":
                print("Thanks for playing! Bye!")
                break

    def play_round(self):
        current = self.player1
        while True:
            self.board.display_board()
            print(f"{current.name}'s turn ({current.symbol})")

            if current.is_computer:
                move = self.get_computer_move()
            else:
                move = input("Enter your move (e.g., A1): ").upper()
                while not self.board.make_move(move, current.symbol):
                    print("Invalid move. Try again.")
                    move = input("Enter your move (e.g., A1): ").upper()
                continue

            self.board.make_move(move, current.symbol)

            if self.board.check_win(current.symbol):
                self.board.display_board()
                print(f"{current.name} wins!")
                self.scores[current.symbol] += 1
                break
            elif self.board.is_full():
                self.board.display_board()
                print("It's a draw!")
                self.scores["Draws"] += 1
                break

            current = self.player2 if current == self.player1 else self.player1

    def get_computer_move(self):
        # AI: win -> block -> center -> corners -> random
        for move in self.board.get_empty_positions():
            self.board.make_move(move, "O")
            if self.board.check_win("O"):
                return move
            self.board.make_move(move, " ")  # undo

        for move in self.board.get_empty_positions():
            self.board.make_move(move, "X")
            if self.board.check_win("X"):
                self.board.make_move(move, " ")
                return move
            self.board.make_move(move, " ")

        if self.board.make_move("B2", "O"):
            return "B2"

        for move in ["A1", "A3", "C1", "C3"]:
            if self.board.make_move(move, "O"):
                return move

        return random.choice(self.board.get_empty_positions())

    def show_scores(self):
        print("\nCurrent Scoreboard:")
        print(f"{self.player1.name} (X): {self.scores['X']}")
        print(f"{self.player2.name} (O): {self.scores['O']}")
        print(f"Draws: {self.scores['Draws']}")
        print("-" * 25)

# Run the game
if __name__ == "__main__":
    game = TicTacToeGame()
    game.play()
