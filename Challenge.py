import tkinter as tk
from tkinter import messagebox
import random
import time
from Menu import MainMenu

class ChallengeGame (tk.Tk) :
    def __init__ (self) :
        super ().__init__ ()
        self.title ("Snake Challenge"); self.geometry ("800x800"); self.resizable (False, False)
        self.width = 1600; self.height = 1600; self.screen_width = 800; self.screen_height = 800; self.sz = 20
        self.score = 0; self.level = 1; self.v = 200; self.dir = 'Right'
        mid_x = self.width // 2; mid_y = self.height // 2 # 初始蛇的位置设置在屏幕中央
        self.snake = [(mid_x, mid_y), (mid_x - self.sz, mid_y), (mid_x - 2 * self.sz, mid_y)]
        self.obstacles = []; self.treasures = []  # 宝藏列表
        self.f = False; self.pre = time.time (); self.st = time.time ()
        self.nav_size = 100; self.la = 0
        self.view_x = mid_x - self.screen_width // 2; self.view_y = mid_y - self.screen_height // 2
        self.game_frame = tk.Frame (self)
        self.canvas = tk.Canvas (self.game_frame, bg = 'black', width = self.screen_width, height = self.screen_height)
        self.nav_canvas = tk.Canvas (self.game_frame, bg = 'gray', width = self.nav_size, height = self.nav_size)
        self.timer = 60  # 设置时间为60秒
        self.mx_tr = 20  # 目标宝藏数量
        self.direction_queue = []  # 方向缓冲区
        self.start_game ()

    def start_game (self) : 
        self.pre = time.time ()
        self.game_frame.pack (fill = "both", expand = True)
        self.canvas.pack ()
        self.nav_canvas.place (x = self.screen_width - self.nav_size - 10, y = 10)  # 右上角放置导航图
        self.focus_force ()
        self.setup_ui (); self.run ()

    def setup_ui (self) :
        self.init ()
        self.bind ("<KeyPress>", self.modify_dir)
        self.generate_maze ()  # 生成迷宫和宝藏

    def init (self) :
        self.canvas.delete ('all'); self.nav_canvas.delete ('all')
        for x, y in self.snake: 
            if self.check_view (x, y) :
                screen_x, screen_y = self.coords_modify (x, y)
                self.canvas.create_rectangle(screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'green')
        for x, y in self.obstacles : 
            if self.check_view(x, y) :
                screen_x, screen_y = self.coords_modify (x, y)
                self.canvas.create_rectangle (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'gray')
        for tx, ty in self.treasures :  # 绘制宝藏
            if self.check_view(tx, ty) :
                screen_x, screen_y = self.coords_modify (tx, ty)
                self.canvas.create_oval (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'cyan')  # 宝藏用青色表示
        self.draw_navigation ()
        self.canvas.create_text (50, 10, text = f"Time: {int (self.timer - (time.time() - self.st))}s", fill = 'red', anchor = 'nw', font = ('Youyuan', 12))
        self.canvas.create_text (50, 30, text = f"Score: {self.score}", fill = 'red', anchor = 'nw', font = ('Youyuan', 12))

    def check_view (self, x, y): return self.view_x <= x < self.view_x + self.screen_width and self.view_y <= y < self.view_y + self.screen_height

    def coords_modify (self, x, y): return x - self.view_x, y - self.view_y

    def run (self) :
        if not self.f :
            self.move (); self.adjust_viewport();  # 调整视口位置
            self.after (int (self.v), self.run)
        else : self.end ()

    def move (self) :
        # 从方向缓冲区中获取最新的方向
        if self.direction_queue:
            self.dir = self.direction_queue.pop(0)  # 取出第一个方向并应用

        dx, dy = self.snake[0]
        if self.dir == 'Left' : dx -= self.sz
        elif self.dir == 'Right' : dx += self.sz
        elif self.dir == 'Up' : dy -= self.sz
        elif self.dir == 'Down' : dy += self.sz
        nw = (dx, dy)
        if self.check (nw) : self.f = True; return
        if nw in self.treasures :  # 检测是否拾取宝藏
            self.score += 10; self.treasures.remove (nw)
            self.gen_treasure ()  # 动态生成新的宝藏
        self.snake = [nw] + self.snake[:-1]
        self.init ()
        # 检查时间是否耗尽
        if time.time() - self.st > self.timer : self.f = True

    def check (self, new_head) : # 出界结束
        x, y = new_head
        if x < 0 or x >= self.width or y < 0 or y >= self.height or new_head in self.snake or new_head in self.obstacles : return True
        return False

    def adjust_viewport (self):
        x, y = self.snake[0]
        delta = self.sz * 8
        if x < self.view_x + delta : self.view_x = max (0, x - delta)
        elif x >= self.view_x + self.screen_width - delta : self.view_x = min (self.width - self.screen_width, x - self.screen_width + delta)
        if y < self.view_y + delta : self.view_y = max (0, y - delta)
        elif y >= self.view_y + self.screen_height - delta : self.view_y = min (self.height - self.screen_height, y - self.screen_height + delta)

    def draw_navigation (self):
        theta = self.nav_size / self.width
        self.nav_canvas.delete ('all')
        self.nav_canvas.create_rectangle (0, 0, self.nav_size, self.nav_size, outline = 'black')
        view_x1 = self.view_x * theta; view_y1 = self.view_y * theta
        view_x2 = (self.view_x + self.screen_width) * theta; view_y2 = (self.view_y + self.screen_height) * theta
        self.nav_canvas.create_rectangle(view_x1, view_y1, view_x2, view_y2, outline = 'white')
        x, y = self.snake[0]; nx = x * theta; ny = y * theta
        self.nav_canvas.create_oval(nx - 2, ny - 2, nx + 2, ny + 2, fill = 'red')
        for tx, ty in self.treasures :
            ntx = tx * theta; nty = ty * theta
            self.nav_canvas.create_oval (ntx - 2, nty - 2, ntx + 2, nty + 2, fill = 'green')  # 宝藏用绿色表示

    def generate_maze (self) :
        density = 0.15 + random.uniform (0,0.1)  # 障碍物密度
        safe_r = 4 + random.randint (0,4)  # 保护半径(该区域没有障碍物)
        self.obstacles.clear (); self.treasures.clear ()
        start_x, start_y = self.snake[0]
        safe_zone = set ()
        for dx in range (-safe_r, safe_r + 1) :
            for dy in range (-safe_r, safe_r + 1) : safe_zone.add ((start_x + dx * self.sz, start_y + dy * self.sz))
        for x in range (0, self.width, self.sz) :
            for y in range (0, self.height, self.sz) :
                if (x, y) not in safe_zone and random.random () < density : self.obstacles.append ((x, y))
        for i in range (self.mx_tr) :self.gen_treasure () # 生成初始宝藏

    def gen_treasure (self) :
        while len (self.treasures) < self.mx_tr :
            tx = random.randint (0, (self.width // self.sz) - 1) * self.sz
            ty = random.randint (0, (self.height // self.sz) - 1) * self.sz
            if (tx, ty) not in self.obstacles and (tx, ty) not in self.snake and (tx, ty) not in self.treasures :
                self.treasures.append ((tx, ty))

    def modify_dir (self, event) :
        cur = time.time ()
        if cur - self.la < 0.1 : return
        self.la = cur
        opp = {'Left' : 'Right', 'Right' : 'Left', 'Up' : 'Down', 'Down' : 'Up'}
        if event.keysym in ['Left', 'Right', 'Up', 'Down'] :
            if event.keysym != opp.get (self.dir) :
                self.direction_queue.append(event.keysym)  # 将新方向存入缓冲区

    def end (self):
        title = "Game over"
        message = f"Game over!\n\nScore: {self.score}\nTime: {time.time() - self.st:.2f} seconds"
        msg = tk.Toplevel (self)
        msg.title (title);msg.resizable (False, False);msg.geometry ('300x200')
        label = tk.Label (msg, text = message, font = ('Youyuan', 12), bg = 'white', fg = 'red')
        label.pack (expand = True, fill ='both', padx = 20, pady = 20)
        button = tk.Button (msg, text="OK", command = lambda: [msg.destroy (), self.back ()], font = ('Youyuan', 12), bg = 'lightblue')
        button.pack (pady = 10)
        msg.grab_set ();self.wait_window (msg)

    def back (self) : # 返回主菜单
        self.destroy (); menu = MainMenu (); menu.mainloop ()

def run_challenge () :
    game = ChallengeGame (); game.focus_force (); game.mainloop ()