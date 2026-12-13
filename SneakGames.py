import random
import tkinter as tk

WIDTH = 600
HEIGHT = 400
CELL_SIZE = 20
DELAY_MS = 120


class SnakeGame:
    def __init__(self, root: tk.Tk):
        self.root = root
        self.root.title("Змейка — командная работа Git")

        self.score = 0
        self.game_over = False
        self.direction = "Right"

        # Начальные координаты змейки (голова — первый элемент)
        self.snake = [
            (100, 100),
            (80, 100),
            (60, 100),
        ]
        self.food = None

        self.score_label = tk.Label(root, text=f"Счёт: {self.score}", font=("Arial", 14))
        self.score_label.pack(pady=5)

        self.canvas = tk.Canvas(root, width=WIDTH, height=HEIGHT, bg="black")
        self.canvas.pack()

        self.spawn_food()
        self.root.bind("<KeyPress>", self.on_key_press)
        self.update()

    def spawn_food(self): # генерация еды
        free_cells = [
            (x, y)
            for x in range(0, WIDTH, CELL_SIZE)
            for y in range(0, HEIGHT, CELL_SIZE)
            if (x, y) not in self.snake
        ]
        if free_cells:
            self.food = random.choice(free_cells)
        else:
            self.game_over = True


    def change_direction(self, new_dir: str):
        # TODO [Участник 4]: обновить self.direction, запретив разворот на 180 градусов
        # (например, с "Left" нельзя сразу на "Right")
        pass

    def on_key_press(self, event: tk.Event):
        key = event.keysym
        # TODO [Участник 4]: обработать стрелки / WASD через self.change_direction(...)
        # и перезапуск игры по клавише "r" / "R", если self.game_over == True
        if key in ("Up", "Down", "Left", "Right"):
            self.change_direction(key)

    def move_snake(self):
        head_x, head_y = self.snake[0]
        dx, dy = {
            "Up": (0, -CELL_SIZE),
            "Down": (0, CELL_SIZE),
            "Left": (-CELL_SIZE, 0),
            "Right": (CELL_SIZE, 0),
        }[self.direction]

        new_head = (head_x + dx, head_y + dy)
        self.snake.insert(0, new_head)

	if self.food and new_head == self.food:
            self.score += 1
            self.score_label.config(text=f"Счёт: {self.score}")
            self.spawn_food()
        else:
            self.snake.pop()

    def check_collisions(self):
        head_x, head_y = self.snake[0]
        hit_wall = (
            head_x < 0
            or head_x >= WIDTH
            or head_y < 0
            or head_y >= HEIGHT
        )
        hit_self = (head_x, head_y) in self.snake[1:]
        if hit_wall or hit_self:
            self.game_over = True

    def draw(self):
        self.canvas.delete("all")

        # Отрисовка змейки
        for idx, (x, y) in enumerate(self.snake):
            color = "lime" if idx == 0 else "green"
            self.canvas.create_rectangle(
                x, y, x + CELL_SIZE, y + CELL_SIZE, fill=color, outline="black"
            )

        # Отрисовка еды
        if self.food:
            fx, fy = self.food
            self.canvas.create_oval(
                fx, fy, fx + CELL_SIZE, fy + CELL_SIZE, fill="red", outline="black"

    # Запрет разворота на 180 градусов
    def change_direction(self, new_dir: str):
        opposite = {
            "Up": "Down",
            "Down": "Up",
            "Left": "Right",
            "Right": "Left",
        }
        if opposite.get(new_dir) != self.direction:
            self.direction = new_dir

    # Перезапуск игры
    def restart_game(self):
        self.score = 0
        self.score_label.config(text=f"Счёт: {self.score}")
        self.game_over = False
        self.direction = "Right"
        self.snake = [
            (100, 100),
            (80, 100),
            (60, 100),
        ]
        self.food = None
        self.spawn_food()

    # Управление змейкой
    def on_key_press(self, event: tk.Event):
        key = event.keysym
        key_map = {
            "Up": "Up",
            "w": "Up",
            "W": "Up",
            "Down": "Down",
            "s": "Down",
            "S": "Down",
            "Left": "Left",
            "a": "Left",
            "A": "Left",
            "Right": "Right",
            "d": "Right",
            "D": "Right",
        }
        if key in key_map:
            self.change_direction(key_map[key])
        elif key in ("r", "R") and self.game_over:
            self.restart_game()