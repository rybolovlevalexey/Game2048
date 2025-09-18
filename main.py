import tkinter as tk
from random import randint


class Game2048:
    cell_size = 100
    border_thickness = 3
    square_count = 4

    def __init__(self, square_count):
        self.square_count = square_count
        self.rows = self.square_count
        self.cols = self.square_count
        self.canvas_width = self.cols * self.cell_size + (self.cols + 1) * self.border_thickness
        self.canvas_height = self.rows * self.cell_size + (self.rows + 1) * self.border_thickness

        self.game_on = True
        self.field = [[0] * self.square_count for i in range(self.square_count)]
        self.colors = {2: "gainsboro", 4: "moccasin", 8: "light salmon", 16: "darkorange", 32: "lightcoral",
                       64: "darkred", 128: "lemonchiffon", 256: "yellow",
                       512: "goldenrod", 1024: "darkkhaki", 2048: "#9B870C"}
        for i in range(self.square_count):
            if i not in self.colors.keys():
                self.colors[i] = "red"
        # установка стартовых клеток
        self.start_game()

        self.root = tk.Tk()
        self.root.title("2048")
        self.canvas = tk.Canvas(self.root, width=self.canvas_width, height=self.canvas_height, bg="dimgray", highlightthickness=0)
        self.canvas.pack()

    def start_game(self):
        self.game_on = True
        self.field = [[0] * self.square_count for i in range(self.square_count)]
        x1, y1 = randint(0, self.square_count - 1), randint(0, self.square_count - 1)
        x2, y2 = randint(0, self.square_count - 1), randint(0, self.square_count - 1)
        while (x1, y1) == (x2, y2):
            x2, y2 = randint(0, self.square_count - 1), randint(0, self.square_count - 1)
        self.field[x1][y1] = 2
        self.field[x2][y2] = 4

    def play(self):
        self.repaint_field()

        self.root.bind("<Up>", self.button_pressed)
        self.root.bind("<Down>", self.button_pressed)
        self.root.bind("<Left>", self.button_pressed)
        self.root.bind("<Right>", self.button_pressed)

        self.root.mainloop()

    def show_message(self, parent, text, color="red"):
        banner = tk.Toplevel(parent)
        banner.attributes("-fullscreen", True)
        banner.configure(bg=color)

        label = tk.Label(
            banner,
            text=text,
            font=("Arial", 120, "bold"),
            fg="white",
            bg=color
        )
        label.pack(expand=True)

        def on_escape(event=None):
            banner.destroy()
            self.show_choice_window(parent)

        banner.bind("<Escape>", lambda e: on_escape())
        banner.focus_set()

    def check_win(self, need_number=2048):
        if not self.game_on:
            return

        flag_win = False

        for i in range(self.square_count):
            for j in range(self.square_count):
                if self.field[i][j] == need_number:
                    flag_win = True

        if flag_win:
            self.show_message(self.root, "You win", "green")

    def check_lose(self):
        if not self.game_on:
            return

        flag_lose = True

        for i in range(self.square_count):
            for j in range(self.square_count):
                if self.field[i][j] == 0:
                    flag_lose = False

        if flag_lose:
            for i in range(self.square_count):
                for j in range(self.square_count):
                    a = self.field[i][j - 1] if j > 0 else -1
                    b = self.field[i][j + 1] if j < self.square_count - 1 else -1
                    c = self.field[i - 1][j] if i > 0 else -1
                    d = self.field[i + 1][j] if i < self.square_count - 1 else -1
                    if self.field[i][j] == a or self.field[i][j] == b or self.field[i][j] == c or self.field[i][j] == d:
                        flag_lose = False

        if flag_lose:
            self.game_on = False
            self.show_message(self.root, "You lose", "red")

    def show_choice_window(self, parent):
        choice = tk.Toplevel(parent)
        choice.title("Меню")
        choice.geometry("400x200")

        tk.Label(choice, text="Что делаем дальше?", font=("Arial", 16)).pack(pady=20)

        def restart():
            choice.destroy()
            self.start_game()
            self.repaint_field()

        tk.Button(choice, text="Играть снова", font=("Arial", 14), command=lambda: restart()).pack(pady=10)
        tk.Button(choice, text="Выйти", font=("Arial", 14), command=parent.quit).pack(pady=10)


    def repaint_field(self):
        # поле и границы
        for r in range(self.square_count):
            for c in range(self.square_count):
                x1 = self.border_thickness + c * (self.cell_size + self.border_thickness)
                y1 = self.border_thickness + r * (self.cell_size + self.border_thickness)
                x2 = x1 + self.cell_size
                y2 = y1 + self.cell_size
                self.canvas.create_rectangle(x1, y1, x2, y2, fill="darkgray", outline="")

        for i in range(self.square_count):
            for j in range(self.square_count):
                if self.field[i][j] != 0:
                    text = str(self.field[i][j])
                    digits = len(text)
                    font_size = {1: int(self.cell_size * 0.6), 2: int(self.cell_size * 0.5),
                                 3: int(self.cell_size * 0.4), 4: int(self.cell_size * 0.3)}[digits]

                    x1 = self.border_thickness + j * (self.cell_size + self.border_thickness)
                    y1 = self.border_thickness + i * (self.cell_size + self.border_thickness)
                    x2 = x1 + self.cell_size
                    y2 = y1 + self.cell_size

                    self.canvas.create_rectangle(
                        x1, y1, x2, y2,
                        fill=self.colors[self.field[i][j]], outline="")
                    self.canvas.create_text(
                        (x1 + x2) // 2,
                        (y1 + y2) // 2,
                        text=text,
                        font=("Arial", font_size, "bold"),
                        fill="black"
                    )

    def button_pressed(self, event):
        if not self.game_on:
            return None

        old_field = list(elem[:] for elem in self.field)
        if event.keysym == "Up":
            self.button_move(event)
        elif event.keysym == "Down":
            self.button_move(event)
        elif event.keysym == "Right":
            self.button_move(event)
        elif event.keysym == "Left":
            self.button_move(event)

        if old_field != self.field:
            # новая клетка
            x, y = randint(0, self.square_count - 1), randint(0, self.square_count - 1)
            while self.field[x][y] != 0:
                x, y = randint(0, self.square_count - 1), randint(0, self.square_count - 1)
            self.field[x][y] = 2

            self.repaint_field()

        self.check_win()
        self.check_lose()

    def button_move(self, event):
        for j in range(self.square_count):
            sp = list()
            if event.keysym == "Up" or event.keysym == "Down":
                sp = list(self.field[i][j] for i in range(self.square_count))
            elif event.keysym == "Left" or event.keysym == "Right":
                sp = self.field[j]

            if sp != [0, 0, 0, 0]:
                sp_without_zeros = list()
                for elem in sp:
                    if elem != 0:
                        sp_without_zeros.append(elem)
                if event.keysym == "Left" or event.keysym == "Up":
                    sp = sp_without_zeros + [0] * (self.square_count - len(sp_without_zeros))
                elif event.keysym == "Right" or event.keysym == "Down":
                    sp = [0] * (self.square_count - len(sp_without_zeros)) + sp_without_zeros

            res_sp = list(0 for i in range(self.square_count))
            k, d = 0, -1
            if event.keysym == "Left" or event.keysym == "Up":
                k = self.square_count - 1
                d = -1
            elif event.keysym == "Right" or event.keysym == "Down":
                k = 0
                d = 1

            def func(event, k) -> bool:
                if k >= 1 and (event.keysym == "Left" or event.keysym == "Up"):
                    return True
                elif k <= self.square_count - 2 and (event.keysym == "Right" or event.keysym == "Down"):
                    return True
                return False

            while func(event, k):
                if sp[k] == sp[k + d]:
                    res_sp[k + d] = sp[k] * 2
                    k += d * 2
                else:
                    res_sp[k] = sp[k]
                    k += d
                if k == 0 or k == self.square_count - 1:
                    res_sp[k] = sp[k]

            if res_sp != [0, 0, 0, 0]:
                res_sp_without_zeros = list()
                for elem in res_sp:
                    if elem != 0:
                        res_sp_without_zeros.append(elem)

                if event.keysym == "Left" or event.keysym == "Up":
                    res_sp = res_sp_without_zeros + [0] * (self.square_count - len(res_sp_without_zeros))
                elif event.keysym == "Right" or event.keysym == "Down":
                    res_sp = [0] * (self.square_count - len(res_sp_without_zeros)) + res_sp_without_zeros

            if event.keysym == "Up" or event.keysym == "Down":
                for i in range(self.square_count):
                    self.field[i][j] = res_sp[i]
            elif event.keysym == "Left" or event.keysym == "Right":
                for i in range(self.square_count):
                    self.field[j][i] = res_sp[i]
game = Game2048(4)
game.play()