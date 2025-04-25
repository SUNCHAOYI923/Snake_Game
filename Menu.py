import tkinter as tk

class MainMenu (tk.Tk) :
    def __init__(self) :
        super ().__init__()
        self.title ("Snake Game")
        self.geometry ("800x800")
        self.resizable (False, False)
        self.configure (bg = "#1E1E1E") 
        self.create_menu ()

    def create_menu (self) :
        self.menu_frame = tk.Frame (self, bg = "#1E1E1E")
        self.menu_frame.pack (fill = "both", expand = True)
        title_label = tk.Label (self.menu_frame,text = "Snake Game",font = ("Youyuan", 50, "bold"),fg = "#4CAF50",bg = "#1E1E1E")
        title_label.pack (pady = 100)
        start_button = tk.Button (
            self.menu_frame,text = "Start Game",font = ("Youyuan", 24, "bold"),
            command = self.start_game,bg = "#4CAF50",fg = "white",
            activebackground = "#45A049",activeforeground = "white",relief = "flat",
            padx = 20,pady = 10,borderwidth = 0,highlightthickness = 0)
        start_button.pack (pady = 30)
        exit_button = tk.Button (
            self.menu_frame,text = "Exit Game",font = ("Youyuan", 24, "bold"),
            command = self.quit,bg = "#F44336",fg = "white",
            activebackground = "#D32F2F",activeforeground = "white",relief = "flat",
            padx = 20,pady = 10,borderwidth = 0,highlightthickness = 0)
        exit_button.pack (pady = 30)

    def start_game (self) :
        from Game import run_game
        self.destroy ();run_game()

if __name__ == "__main__" :
    menu = MainMenu ();menu.mainloop()