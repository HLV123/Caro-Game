# File: gui.py
import tkinter as tk

class GameModeSelector:
    def __init__(self, master):
        self.master = master
        self.master.title("Chọn Chế Độ Chơi")
        self.master.geometry("300x150")

        self.selected_mode = None

        label = tk.Label(master, text="Vui lòng chọn chế độ chơi:", font=("Arial", 12))
        label.pack(pady=10)

        # Nút cho chế độ 2 người chơi
        two_player_button = tk.Button(master, text="2 Người Chơi", command=self.select_two_player_mode, width=20, height=2)
        two_player_button.pack(pady=5)

        # Nút cho chế độ chơi với AI
        ai_button = tk.Button(master, text="Chơi với AI", command=self.select_ai_mode, width=20, height=2)
        ai_button.pack(pady=5)

    def select_two_player_mode(self):
        self.selected_mode = "2_player"
        self.master.destroy()

    def select_ai_mode(self):
        self.selected_mode = "ai"
        self.master.destroy()

def get_game_mode():
    root = tk.Tk()
    app = GameModeSelector(root)
    root.mainloop()
    return app.selected_mode