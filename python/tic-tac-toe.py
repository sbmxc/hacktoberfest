from tkinter import *
from tkinter.messagebox import showinfo
import warnings

warnings.filterwarnings('ignore')

class TicTacToe:
    def __init__(self):
        self.root = Tk()
        self.root.title("Tic Tac Toe")
        self.x = 0
        self.boards = [""] * 10
        self.create_widgets()

    def create_widgets(self):
        self.label1 = Label(self.root, text="Player1 : X", font="times 15")
        self.label1.grid(row=0, column=1)

        self.l2 = Label(self.root, text="Player2 : O", font="times 15")
        self.l2.grid(row=0, column=2)

        self.buttons = []
        for i in range(1, 10):
            button = Button(self.root, width=20, height=10, command=lambda number=i: self.define_sign(number))
            button.grid(row=(i-1)//3 + 1, column=(i-1)%3 + 1)
            self.buttons.append(button)

    def define_sign(self, number):
        if number in range(1, 10) and self.boards[number] == "":
            self.boards[number] = "X" if self.x % 2 == 0 else "O"
            self.buttons[number-1].config(text=self.boards[number])
            self.x += 1
            if self.result(self.boards, self.boards[number]):
                showinfo("Result", "Player1 wins" if self.boards[number] == "X" else "Player2 wins")
                self.root.destroy()
            elif self.x > 8:
                showinfo("Result", "Match Tied")
                self.root.destroy()

    def result(self, boards, mark):
        winning_combinations = [(1, 2, 3), (4, 5, 6), (7, 8, 9), (1, 4, 7), (2, 5, 8), (3, 6, 9), (1, 5, 9), (3, 5, 7)]
        for combination in winning_combinations:
            if all(boards[i] == mark for i in combination):
                return True
        return False

    def run(self):
        self.root.mainloop()

if __name__ == "__main__":
    game = TicTacToe()
    game.run()
