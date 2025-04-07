import tkinter as tk
from Game import SnakeGame


class MainMenu(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Snake Game")
        self.geometry("800x800")
        self.resizable(False, False)

        # Set a background color or gradient (using a solid color for simplicity)
        self.configure(bg="#1E1E1E")  # Dark background for a modern look

        # Initialize the menu screen
        self.create_menu()

    def create_menu(self):
        """Create the menu screen with 'Start Game' and 'Exit Game' buttons."""
        self.menu_frame = tk.Frame(self, bg="#1E1E1E")  # Match background color
        self.menu_frame.pack(fill="both", expand=True)

        # Title label
        title_label = tk.Label(
            self.menu_frame,
            text="Snake Game",
            font=("Arial", 50, "bold"),
            fg="#4CAF50",  # Green text color
            bg="#1E1E1E"   # Dark background
        )
        title_label.pack(pady=100)

        # Start Game button
        start_button = tk.Button(
            self.menu_frame,
            text="Start Game",
            font=("Arial", 24, "bold"),
            command=self.start_game,
            bg="#4CAF50",  # Green button
            fg="white",
            activebackground="#45A049",  # Slightly darker green on hover
            activeforeground="white",
            relief="flat",  # Flat design for modern look
            padx=20,
            pady=10,
            borderwidth=0,
            highlightthickness=0
        )
        start_button.pack(pady=30)

        # Exit Game button
        exit_button = tk.Button(
            self.menu_frame,
            text="Exit Game",
            font=("Arial", 24, "bold"),
            command=self.quit,
            bg="#F44336",  # Red button
            fg="white",
            activebackground="#D32F2F",  # Slightly darker red on hover
            activeforeground="white",
            relief="flat",  # Flat design for modern look
            padx=20,
            pady=10,
            borderwidth=0,
            highlightthickness=0
        )
        exit_button.pack(pady=30)

    def start_game(self):
        """Switch to the game screen and start the game."""
        self.destroy()  # Close the menu window
        game = SnakeGame()  # Start the game
        game.focus_force()  # Ensure the game window gets focus
        game.mainloop()


if __name__ == "__main__":
    menu = MainMenu()
    menu.mainloop()