import tkinter as tk
from tkinter import messagebox
import random
import time
from Menu import MainMenu

class SnakeGame (tk.Tk) :
    def __init__ (self) :
        super ().__init__ ()
        self.title ("Snake Game"); self.geometry ("800x800"); self.resizable (False, False)
        self.width = 1600; self.height = 1600; self.screen_width = 800; self.screen_height = 800; self.sz = 20
        self.score = 0; self.level = 1; self.v = 100; self.dir = 'Right'
        mid_x = self.width // 2; mid_y = self.height // 2 # 初始蛇的位置设置在屏幕中央
        self.snake = [(mid_x, mid_y), (mid_x - self.sz, mid_y), (mid_x - 2 * self.sz, mid_y)]
        self.foods = []; self.obstacles = []
        self.ai_snakes = [];self.ai_mx = 5;self.ai_score = 6
        self.f = False; self.pre = time.time (); self.st = time.time (); self.max_obstacles = 300
        self.nav_size = 100; self.la = 0
        self.view_x = mid_x - self.screen_width // 2; self.view_y = mid_y - self.screen_height // 2
        self.game_frame = tk.Frame (self)
        self.canvas = tk.Canvas (self.game_frame, bg = 'black', width = self.screen_width, height = self.screen_height)
        self.nav_canvas = tk.Canvas (self.game_frame, bg = 'gray', width = self.nav_size, height = self.nav_size)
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
        self.gen_food ()  # 开局只生成食物，不生成障碍物

    def init (self) :
        self.canvas.delete ('all'); self.nav_canvas.delete ('all')
        for x, y in self.snake: 
            if self.check_view (x, y) :
                screen_x, screen_y = self.coords_modify (x, y)
                self.canvas.create_rectangle(screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'green')
        for food_type, fx, fy, ft in self.foods :
            if self.check_view (fx, fy) :
                screen_x, screen_y = self.coords_modify (fx, fy)
                if food_type == 'circle' : self.canvas.create_oval (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'red')
                elif food_type == 'square' : self.canvas.create_rectangle (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'yellow')
                elif food_type == 'lightning' : self.canvas.create_polygon (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz // 2, screen_x, screen_y + self.sz, fill = 'blue') #加速
                elif food_type == 'turtle' : self.canvas.create_polygon (screen_x, screen_y, screen_x + self.sz // 2, screen_y + self.sz, screen_x + self.sz, screen_y, fill = 'purple') #减速
        for x, y in self.obstacles : 
            if self.check_view (x, y) :
                screen_x, screen_y = self.coords_modify (x, y)
                self.canvas.create_rectangle (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'gray')
        for ai_snake in self.ai_snakes :  # 绘制AI小蛇
            for x, y in ai_snake ['body'] :
                if self.check_view (x, y) :
                    screen_x, screen_y = self.coords_modify (x, y)
                    self.canvas.create_rectangle (screen_x, screen_y, screen_x + self.sz, screen_y + self.sz, fill = 'orange')
        self.draw_navigation ()

    def check_view (self, x, y) : return self.view_x <= x < self.view_x + self.screen_width and self.view_y <= y < self.view_y + self.screen_height

    def coords_modify (self, x, y) : return x - self.view_x, y - self.view_y

    def run (self) :
        if not self.f :
            self.move (); self.dynamic_speed (); self.dynamic_food ()
            if time.time () - self.pre > 2 : self.dynamic_obstacle ()
            self.update_ai_snakes ()
            self.adjust_viewport ();self.after (int (self.v), self.run)
        else : self.end ()

    def move (self) :
        dx, dy = self.snake[0]
        if self.dir == 'Left' : dx -= self.sz
        elif self.dir == 'Right' : dx += self.sz
        elif self.dir == 'Up' : dy -= self.sz
        elif self.dir == 'Down' : dy += self.sz
        nw = (dx, dy)
        if self.check (nw) : self.f = True; return
        for i, food in enumerate (self.foods) :
            food_type, fx, fy, ft = food
            if nw == (fx, fy) :
                if food_type == 'circle' : self.score += 1
                elif food_type == 'square' : self.score += 2
                elif food_type == 'lightning' : self.score += 1;self.v = max (50, self.v - 10)
                elif food_type == 'turtle' : self.score += 1;self.v += 5
                self.snake.insert (0, nw); self.foods.pop (i); break
        else : self.snake = [nw] + self.snake[:-1]
        self.init ()
        if self.score % self.ai_score == 0 and self.score > 0 and len (self.ai_snakes) < self.ai_mx :self.generate_ai_snake ()

    def check (self, new_head) : # 出界结束
        x, y = new_head
        if x < 0 or x >= self.width or y < 0 or y >= self.height or new_head in self.snake or new_head in self.obstacles : return True
        for ai_snake in self.ai_snakes :
            if new_head in ai_snake ['body'] : return True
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

    def gen_food (self) :
        num_foods = random.randint (15, 20)
        safe_zone = self.get_safe_zone ()
        while len (self.foods) < num_foods :
            food_type = random.choice (['circle', 'square', 'lightning', 'turtle'])
            fx = random.randint(0, (self.width // self.sz) - 1) * self.sz
            fy = random.randint(0, (self.height // self.sz) - 1) * self.sz
            if (fx, fy) not in safe_zone and (food_type, fx, fy, time.time()) not in self.foods:
                self.foods.append ((food_type, fx, fy, time.time()))

    def dynamic_food (self) :
        self.foods = [(ft, fx, fy, t) for ft, fx, fy, t in self.foods if time.time() - t < 8]
        if random.random () < 0.45 : self.gen_food ()

    def gen_obstacle (self) : # 随机生成障碍物，但避免出现在蛇的周围
        if len(self.obstacles) >= self.max_obstacles: return
        safe_zone = self.get_safe_zone ()
        while len(self.obstacles) < self.max_obstacles: 
            x = random.randint (0, (self.width // self.sz) - 1) * self.sz
            y = random.randint (0, (self.height // self.sz) - 1) * self.sz
            if (x, y) not in safe_zone and (x, y) not in self.obstacles:
                self.obstacles.append ((x, y)); break

    def dynamic_obstacle (self) :
        if random.random () < 0.1 and self.obstacles : self.obstacles.pop (random.randint (0, len (self.obstacles) - 1))
        if random.random () < 0.5 and len (self.obstacles) < self.max_obstacles : self.gen_obstacle ()

    def get_safe_zone (self) :
        safe_zone = set ()
        for sx, sy in self.snake :
            for dx in (-self.sz * 2, -self.sz, 0, self.sz, self.sz * 2) :
                for dy in (-self.sz * 2, -self.sz, 0, self.sz, self.sz * 2) : safe_zone.add ((sx + dx, sy + dy))
        return safe_zone

    def modify_dir (self, event) :
        cur = time.time ()
        if cur - self.la < 0.1 : return
        self.la = cur
        if event.keysym in ['Left', 'Right', 'Up', 'Down'] :
            if event.keysym !=self.get_opposite_dir (self.dir) : self.dir = event.keysym

    def dynamic_speed (self) : # 自动增速   
        if time.time () - self.pre > 10 :
            self.v = max (50, self.v - 3)
            self.pre = time.time ()

    def end (self) :
        message = f"Game Over!\n\nScore: {self.score}\nLength: {len(self.snake)}\nTime: {time.time() - self.st:.2f} seconds"       
        msg = tk.Toplevel (self)
        msg.title ("Game Over");msg.resizable (False, False);msg.geometry ('300x200')
        label = tk.Label (msg, text = message, font = ('Youyuan', 12), bg = 'white', fg = 'blue')
        label.pack (expand = True, fill = 'both', padx = 20, pady = 20)
        button = tk.Button (msg, text = "OK", command = lambda: [msg.destroy (), self.back ()], font = ('Youyuan', 12), bg = 'lightblue')
        button.pack (pady = 10)
        msg.grab_set ();self.wait_window (msg)

    def back (self) : # 返回主菜单
        self.destroy (); menu = MainMenu (); menu.mainloop ()

    def generate_ai_snake (self) :
        if len (self.ai_snakes) >= self.ai_mx : return
        safe_zone = self.get_safe_zone ()
        attempts = 0
        while attempts < 100 :
            x = random.randint (0, (self.width // self.sz) - 1) * self.sz
            y = random.randint (0, (self.height // self.sz) - 1) * self.sz
            head = (x, y)
            if head not in safe_zone and head not in self.obstacles :
                dir = random.choice (['Left', 'Right', 'Up', 'Down'])
                length = random.randint (3, 5)
                body = [head]
                valid = True
                for i in range (1, length) :
                    if dir == 'Left' : new_part = (head[0] - i * self.sz, head[1])
                    elif dir == 'Right' : new_part = (head[0] + i * self.sz, head[1])
                    elif dir == 'Up' : new_part = (head[0], head[1] - i * self.sz)
                    elif dir == 'Down' : new_part = (head[0], head[1] + i * self.sz)
                    if new_part in safe_zone or new_part in self.obstacles :
                        valid = False
                        break
                    body.append (new_part)
                if valid :
                    self.ai_snakes.append ({'body': body, 'dir': dir})
                    return
            attempts += 1

    def update_ai_snakes (self) :
        for ai_snake in self.ai_snakes [:] : self.move_ai_snake (ai_snake)

    def move_ai_snake (self, ai_snake) :
        head = ai_snake ['body'][0]
        dir = ai_snake ['dir']
        x, y = head
        if dir == 'Left' : new_head = (x - self.sz, y)
        elif dir == 'Right' : new_head = (x + self.sz, y)
        elif dir == 'Up' : new_head = (x, y - self.sz)
        elif dir == 'Down' : new_head = (x, y + self.sz)
        if self.auto_dir (new_head, ai_snake) :
            dirs = ['Left', 'Right', 'Up', 'Down']
            dirs.remove (self.get_opposite_dir (dir))
            new_dir = random.choice (dirs)
            ai_snake ['dir'] = new_dir
            return
        ai_snake ['body'] = [new_head] + ai_snake ['body'][:-1]
        if new_head in self.snake : self.ai_snakes.remove (ai_snake);self.score += 1

    def auto_dir (self, new_head, ai_snake) :
        x, y = new_head
        if x < 0 or x >= self.width or y < 0 or y >= self.height : return True
        if new_head in ai_snake ['body'][1:] : return True
        if new_head in self.obstacles : return True
        return False

    def get_opposite_dir (self, dir) :
        return {'Left': 'Right', 'Right': 'Left', 'Up': 'Down', 'Down': 'Up'}.get (dir)

def run_game () :
    game = SnakeGame (); game.focus_force (); game.mainloop ()