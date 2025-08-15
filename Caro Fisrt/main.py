# File: main.py
import tkinter as tk
from tkinter import messagebox
import board as b
import game as g
import ai_player as ai

class TicTacToeGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic-Tac-Toe")
        
        self.board = b.create_board()
        self.current_player_symbol = 'X'
        self.game_mode = None
        self.game_over = False
        self.player_names = {'X': 'Người chơi 1', 'O': 'Người chơi 2'}
        
        # Thêm biến lưu thiết lập game
        self.win_length = 3
        self.is_blocking_rule_active = False

        self.cell_size = 30
        self.canvas_size = b.BOARD_SIZE * self.cell_size
        
        self.main_frame = tk.Frame(self.master)
        self.main_frame.pack()

        self.status_label = tk.Label(self.main_frame, text="Vui lòng chọn chế độ chơi", font=("Arial", 16))
        self.status_label.pack(pady=10)

        self.mode_frame = tk.Frame(self.main_frame)
        self.mode_frame.pack(pady=10)
        self.two_player_btn = tk.Button(self.mode_frame, text="2 Người Chơi", command=lambda: self.get_game_settings("2_player"))
        self.two_player_btn.pack(side=tk.LEFT, padx=10)
        self.ai_btn = tk.Button(self.mode_frame, text="Chơi với AI", command=lambda: self.get_game_settings("ai"))
        self.ai_btn.pack(side=tk.LEFT, padx=10)

        self.canvas = None
    
    def get_game_settings(self, mode):
        self.game_mode = mode
        settings_window = tk.Toplevel(self.master)
        settings_window.title("Cài Đặt Game")

        tk.Label(settings_window, text="Độ dài để thắng:", font=("Arial", 12)).pack(pady=5)
        win_length_entry = tk.Entry(settings_window)
        win_length_entry.insert(0, str(self.win_length))
        win_length_entry.pack(pady=5)

        blocking_var = tk.BooleanVar(value=self.is_blocking_rule_active)
        blocking_checkbox = tk.Checkbutton(settings_window, text="Áp dụng luật chặn 2 đầu", variable=blocking_var)
        blocking_checkbox.pack(pady=5)

        def confirm_settings():
            try:
                self.win_length = int(win_length_entry.get())
                if self.win_length < 3:
                    messagebox.showerror("Lỗi", "Độ dài phải lớn hơn hoặc bằng 3.")
                    return
                self.is_blocking_rule_active = blocking_var.get()
                settings_window.destroy()
                
                if self.game_mode == "2_player":
                    self.get_player_names()
                else:
                    self.start_game()
            except ValueError:
                messagebox.showerror("Lỗi", "Độ dài phải là một số nguyên.")
        
        tk.Button(settings_window, text="Tiếp tục", command=confirm_settings).pack(pady=10)

    def get_player_names(self):
        name_window = tk.Toplevel(self.master)
        name_window.title("Nhập Tên")
        
        tk.Label(name_window, text="Tên người chơi 'X':").pack(pady=5)
        player1_name = tk.Entry(name_window)
        player1_name.insert(0, "Người chơi 1")
        player1_name.pack(pady=5)

        tk.Label(name_window, text="Tên người chơi 'O':").pack(pady=5)
        player2_name = tk.Entry(name_window)
        player2_name.insert(0, "Người chơi 2")
        player2_name.pack(pady=5)

        def confirm_names():
            self.player_names['X'] = player1_name.get()
            self.player_names['O'] = player2_name.get()
            name_window.destroy()
            self.start_game()
        
        tk.Button(name_window, text="Bắt đầu", command=confirm_names).pack(pady=10)

    def start_game(self):
        self.game_over = False
        self.board = b.create_board()
        self.current_player_symbol = 'X'

        self.mode_frame.pack_forget()
        
        if not self.canvas:
            self.canvas = tk.Canvas(self.main_frame, width=self.canvas_size, height=self.canvas_size, bg="white")
            self.canvas.bind("<Button-1>", self.handle_click)
        
        self.canvas.pack()
        
        self.draw_board()
        self.update_status_label()

    def draw_board(self):
        self.canvas.delete("all")
        for i in range(b.BOARD_SIZE + 1):
            self.canvas.create_line(i * self.cell_size, 0, i * self.cell_size, self.canvas_size)
            self.canvas.create_line(0, i * self.cell_size, self.canvas_size, i * self.cell_size)
        
        for row in range(b.BOARD_SIZE):
            for col in range(b.BOARD_SIZE):
                player = self.board[row][col]
                if player != ' ':
                    x1 = col * self.cell_size
                    y1 = row * self.cell_size
                    x2 = x1 + self.cell_size
                    y2 = y1 + self.cell_size
                    if player == 'X':
                        self.canvas.create_line(x1+5, y1+5, x2-5, y2-5, fill="blue", width=2)
                        self.canvas.create_line(x1+5, y2-5, x2-5, y1+5, fill="blue", width=2)
                    else:
                        self.canvas.create_oval(x1+5, y1+5, x2-5, y2-5, outline="red", width=2)

    def handle_click(self, event):
        if self.game_over:
            return

        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if b.make_move(self.board, row, col, self.current_player_symbol):
            self.draw_board()
            self.check_game_status(row, col)

    def check_game_status(self, row, col):
        if g.check_win(self.board, row, col, self.current_player_symbol, self.win_length, self.is_blocking_rule_active):
            self.game_over = True
            messagebox.showinfo("Game Over", f"Người chơi '{self.player_names[self.current_player_symbol]}' đã thắng!")
            self.reset_game()
        elif b.is_full(self.board):
            self.game_over = True
            messagebox.showinfo("Game Over", "Trò chơi hòa!")
            self.reset_game()
        else:
            self.current_player_symbol = 'O' if self.current_player_symbol == 'X' else 'X'
            self.update_status_label()
            if self.game_mode == "ai" and self.current_player_symbol == 'O':
                self.master.after(500, self.ai_turn)

    def update_status_label(self):
        player_name = self.player_names[self.current_player_symbol]
        self.status_label.config(text=f"Lượt của người chơi: {player_name} ({self.current_player_symbol})")

    def ai_turn(self):
        if self.game_over:
            return
        
        row, col = ai.get_best_move(self.board, self.current_player_symbol, self.win_length, self.is_blocking_rule_active)
        if row is not None:
            if b.make_move(self.board, row, col, self.current_player_symbol):
                self.draw_board()
                self.check_game_status(row, col)

    def reset_game(self):
        self.game_over = False
        self.board = b.create_board()
        self.current_player_symbol = 'X'
        self.player_names = {'X': 'Người chơi 1', 'O': 'Người chơi 2'}
        self.status_label.config(text="Vui lòng chọn chế độ chơi")
        self.mode_frame.pack(pady=10)
        self.canvas.pack_forget()

if __name__ == '__main__':
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()