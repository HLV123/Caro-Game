# File: main.py
import tkinter as tk
from tkinter import messagebox, ttk
import board as b
import game as g
import ai_player as ai

class TicTacToeGUI:
    def __init__(self, master):
        self.master = master
        self.master.title("Tic-Tac-Toe Advanced")
        self.master.configure(bg='#f0f0f0')
        
        # Căn giữa cửa sổ
        self.center_window()
        
        self.board = b.create_board()
        self.current_player_symbol = 'X'
        self.game_mode = None
        self.game_over = False
        self.player_names = {'X': 'Người chơi 1', 'O': 'Người chơi 2'}
        
        # Thêm biến lưu thiết lập game
        self.win_length = 5
        self.is_blocking_rule_active = True
        self.ai_difficulty = "Medium"
        
        # Thêm thống kê
        self.stats = {'X': 0, 'O': 0, 'Draw': 0}
        
        self.cell_size = 25
        self.canvas_size = b.BOARD_SIZE * self.cell_size
        
        self.setup_ui()
        
    def center_window(self):
        """Căn giữa cửa sổ trên màn hình"""
        self.master.update_idletasks()
        width = 800
        height = 700
        x = (self.master.winfo_screenwidth() // 2) - (width // 2)
        y = (self.master.winfo_screenheight() // 2) - (height // 2)
        self.master.geometry(f'{width}x{height}+{x}+{y}')
        
    def setup_ui(self):
        """Thiết lập giao diện người dùng"""
        # Main container
        self.main_frame = tk.Frame(self.master, bg='#f0f0f0')
        self.main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            self.main_frame, 
            text="🎮 TIC-TAC-TOE ADVANCED", 
            font=("Arial", 20, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Status label
        self.status_label = tk.Label(
            self.main_frame, 
            text="Vui lòng chọn chế độ chơi", 
            font=("Arial", 14),
            bg='#f0f0f0',
            fg='#34495e'
        )
        self.status_label.pack(pady=5)
        
        # Game mode selection frame
        self.mode_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
        self.mode_frame.pack(pady=20)
        
        # Styled buttons
        button_style = {
            'font': ("Arial", 12, "bold"),
            'width': 15,
            'height': 2,
            'relief': 'raised',
            'bd': 2,
            'cursor': 'hand2'
        }
        
        self.two_player_btn = tk.Button(
            self.mode_frame, 
            text="👥 2 Người Chơi",
            bg='#3498db',
            fg='white',
            command=lambda: self.get_game_settings("2_player"),
            **button_style
        )
        self.two_player_btn.pack(side=tk.LEFT, padx=10)
        
        self.ai_btn = tk.Button(
            self.mode_frame, 
            text="🤖 Chơi với AI",
            bg='#e74c3c',
            fg='white',
            command=lambda: self.get_game_settings("ai"),
            **button_style
        )
        self.ai_btn.pack(side=tk.LEFT, padx=10)
        
        # Stats frame
        self.stats_frame = tk.LabelFrame(
            self.main_frame, 
            text="📊 Thống kê", 
            font=("Arial", 12, "bold"),
            bg='#f0f0f0',
            fg='#2c3e50'
        )
        self.stats_frame.pack(pady=10)
        self.update_stats_display()
        
        # Game settings info
        self.settings_info = tk.Label(
            self.main_frame,
            text=f"⚙️ Cài đặt hiện tại: Độ dài thắng: {self.win_length}, Luật chặn: {'Bật' if self.is_blocking_rule_active else 'Tắt'}",
            font=("Arial", 10),
            bg='#f0f0f0',
            fg='#7f8c8d'
        )
        self.settings_info.pack(pady=5)
        
        self.canvas = None
        self.control_frame = None
    
    def update_stats_display(self):
        """Cập nhật hiển thị thống kê"""
        for widget in self.stats_frame.winfo_children():
            widget.destroy()
            
        stats_text = f"X: {self.stats['X']} thắng | O: {self.stats['O']} thắng | Hòa: {self.stats['Draw']}"
        tk.Label(
            self.stats_frame, 
            text=stats_text, 
            font=("Arial", 10),
            bg='#f0f0f0',
            fg='#2c3e50'
        ).pack(pady=5)
    
    def get_game_settings(self, mode):
        """Hiện dialog cài đặt game"""
        self.game_mode = mode
        settings_window = tk.Toplevel(self.master)
        settings_window.title("⚙️ Cài đặt Game")
        settings_window.geometry("400x350")
        settings_window.configure(bg='#ecf0f1')
        settings_window.transient(self.master)
        settings_window.grab_set()
        
        # Center the settings window
        settings_window.update_idletasks()
        x = (settings_window.winfo_screenwidth() // 2) - (200)
        y = (settings_window.winfo_screenheight() // 2) - (175)
        settings_window.geometry(f'400x350+{x}+{y}')
        
        main_frame = tk.Frame(settings_window, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Win length setting
        tk.Label(main_frame, text="🎯 Độ dài để thắng:", font=("Arial", 12, "bold"), bg='#ecf0f1').pack(pady=5)
        win_length_var = tk.IntVar(value=self.win_length)
        win_length_scale = tk.Scale(
            main_frame, 
            from_=3, 
            to=10, 
            orient=tk.HORIZONTAL,
            variable=win_length_var,
            font=("Arial", 10)
        )
        win_length_scale.pack(pady=5)
        
        # Blocking rule setting
        blocking_var = tk.BooleanVar(value=self.is_blocking_rule_active)
        blocking_checkbox = tk.Checkbutton(
            main_frame, 
            text="🚫 Áp dụng luật chặn 2 đầu", 
            variable=blocking_var,
            font=("Arial", 11),
            bg='#ecf0f1'
        )
        blocking_checkbox.pack(pady=10)
        
        # AI difficulty (only for AI mode)
        if mode == "ai":
            tk.Label(main_frame, text="🤖 Độ khó AI:", font=("Arial", 12, "bold"), bg='#ecf0f1').pack(pady=(20,5))
            difficulty_var = tk.StringVar(value=self.ai_difficulty)
            difficulty_combo = ttk.Combobox(
                main_frame, 
                textvariable=difficulty_var,
                values=["Easy", "Medium", "Hard"],
                state="readonly",
                font=("Arial", 10)
            )
            difficulty_combo.pack(pady=5)
        
        def confirm_settings():
            try:
                self.win_length = win_length_var.get()
                self.is_blocking_rule_active = blocking_var.get()
                if mode == "ai":
                    self.ai_difficulty = difficulty_var.get()
                
                settings_window.destroy()
                
                if self.game_mode == "2_player":
                    self.get_player_names()
                else:
                    self.start_game()
                    
            except Exception as e:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}")
        
        # Buttons
        btn_frame = tk.Frame(main_frame, bg='#ecf0f1')
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame, 
            text="✅ Tiếp tục", 
            command=confirm_settings,
            font=("Arial", 11, "bold"),
            bg='#27ae60',
            fg='white',
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, 
            text="❌ Hủy", 
            command=settings_window.destroy,
            font=("Arial", 11, "bold"),
            bg='#e74c3c',
            fg='white',
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)

    def get_player_names(self):
        """Dialog nhập tên người chơi"""
        name_window = tk.Toplevel(self.master)
        name_window.title("👤 Nhập Tên Người Chơi")
        name_window.geometry("350x200")
        name_window.configure(bg='#ecf0f1')
        name_window.transient(self.master)
        name_window.grab_set()
        
        # Center window
        name_window.update_idletasks()
        x = (name_window.winfo_screenwidth() // 2) - (175)
        y = (name_window.winfo_screenheight() // 2) - (100)
        name_window.geometry(f'350x200+{x}+{y}')
        
        main_frame = tk.Frame(name_window, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        tk.Label(main_frame, text="Tên người chơi 'X':", font=("Arial", 11, "bold"), bg='#ecf0f1').pack(pady=5)
        player1_name = tk.Entry(main_frame, font=("Arial", 10), width=25)
        player1_name.insert(0, "Người chơi 1")
        player1_name.pack(pady=5)

        tk.Label(main_frame, text="Tên người chơi 'O':", font=("Arial", 11, "bold"), bg='#ecf0f1').pack(pady=5)
        player2_name = tk.Entry(main_frame, font=("Arial", 10), width=25)
        player2_name.insert(0, "Người chơi 2")
        player2_name.pack(pady=5)

        def confirm_names():
            self.player_names['X'] = player1_name.get() or "Người chơi 1"
            self.player_names['O'] = player2_name.get() or "Người chơi 2"
            name_window.destroy()
            self.start_game()
        
        tk.Button(
            main_frame, 
            text="🚀 Bắt đầu", 
            command=confirm_names,
            font=("Arial", 11, "bold"),
            bg='#27ae60',
            fg='white',
            cursor='hand2'
        ).pack(pady=15)

    def start_game(self):
        """Bắt đầu game mới"""
        self.game_over = False
        self.board = b.create_board()
        self.current_player_symbol = 'X'

        # Hide mode selection
        self.mode_frame.pack_forget()
        
        # Update settings info
        self.settings_info.config(
            text=f"⚙️ Cài đặt: Độ dài thắng: {self.win_length}, Luật chặn: {'Bật' if self.is_blocking_rule_active else 'Tắt'}"
        )
        
        # Create canvas if not exists
        if not self.canvas:
            game_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
            game_frame.pack(pady=10)
            
            self.canvas = tk.Canvas(
                game_frame, 
                width=self.canvas_size, 
                height=self.canvas_size, 
                bg="white",
                highlightthickness=2,
                highlightbackground="#34495e"
            )
            self.canvas.bind("<Button-1>", self.handle_click)
            self.canvas.bind("<Motion>", self.on_mouse_move)
            self.canvas.pack()
            
            # Control buttons
            self.control_frame = tk.Frame(self.main_frame, bg='#f0f0f0')
            self.control_frame.pack(pady=10)
            
            tk.Button(
                self.control_frame,
                text="🔄 Game Mới",
                command=self.new_game,
                font=("Arial", 10, "bold"),
                bg='#3498db',
                fg='white',
                cursor='hand2'
            ).pack(side=tk.LEFT, padx=5)
            
            tk.Button(
                self.control_frame,
                text="🔧 Reset",
                command=self.show_reset_options,
                font=("Arial", 10, "bold"),
                bg='#e67e22',
                fg='white',
                cursor='hand2'
            ).pack(side=tk.LEFT, padx=5)
            
            tk.Button(
                self.control_frame,
                text="🏠 Menu Chính",
                command=self.reset_game,
                font=("Arial", 10, "bold"),
                bg='#95a5a6',
                fg='white',
                cursor='hand2'
            ).pack(side=tk.LEFT, padx=5)
        
        self.canvas.pack()
        if self.control_frame:
            self.control_frame.pack(pady=10)
        
        self.draw_board()
        self.update_status_label()
        
    def on_mouse_move(self, event):
        """Hiệu ứng hover cho canvas"""
        if self.game_over:
            return
            
        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if 0 <= row < b.BOARD_SIZE and 0 <= col < b.BOARD_SIZE and self.board[row][col] == ' ':
            self.canvas.config(cursor="hand2")
        else:
            self.canvas.config(cursor="")

    def draw_board(self):
        """Vẽ bàn cờ với hiệu ứng đẹp hơn"""
        self.canvas.delete("all")
        
        # Vẽ lưới
        for i in range(b.BOARD_SIZE + 1):
            color = "#34495e" if i % 5 == 0 else "#bdc3c7"
            width = 2 if i % 5 == 0 else 1
            self.canvas.create_line(i * self.cell_size, 0, i * self.cell_size, self.canvas_size, fill=color, width=width)
            self.canvas.create_line(0, i * self.cell_size, self.canvas_size, i * self.cell_size, fill=color, width=width)
        
        # Vẽ quân cờ
        for row in range(b.BOARD_SIZE):
            for col in range(b.BOARD_SIZE):
                player = self.board[row][col]
                if player != ' ':
                    x1 = col * self.cell_size + 3
                    y1 = row * self.cell_size + 3
                    x2 = x1 + self.cell_size - 6
                    y2 = y1 + self.cell_size - 6
                    
                    if player == 'X':
                        # X đỏ với gradient
                        self.canvas.create_line(x1, y1, x2, y2, fill="#e74c3c", width=3, smooth=True)
                        self.canvas.create_line(x1, y2, x2, y1, fill="#e74c3c", width=3, smooth=True)
                    else:
                        # O xanh với gradient
                        self.canvas.create_oval(x1, y1, x2, y2, outline="#3498db", width=3)

    def handle_click(self, event):
        """Xử lý click chuột"""
        if self.game_over:
            return

        col = event.x // self.cell_size
        row = event.y // self.cell_size
        
        if b.make_move(self.board, row, col, self.current_player_symbol):
            self.draw_board()
            self.check_game_status(row, col)

    def check_game_status(self, row, col):
        """Kiểm tra trạng thái game"""
        if g.check_win(self.board, row, col, self.current_player_symbol, self.win_length, self.is_blocking_rule_active):
            self.game_over = True
            self.stats[self.current_player_symbol] += 1
            winner_name = self.player_names[self.current_player_symbol]
            messagebox.showinfo("🎉 Chúc mừng!", f"🏆 {winner_name} ({self.current_player_symbol}) đã thắng!")
            self.update_stats_display()
        elif b.is_full(self.board):
            self.game_over = True
            self.stats['Draw'] += 1
            messagebox.showinfo("🤝 Hòa!", "Trò chơi kết thúc hòa!")
            self.update_stats_display()
        else:
            self.current_player_symbol = 'O' if self.current_player_symbol == 'X' else 'X'
            self.update_status_label()
            if self.game_mode == "ai" and self.current_player_symbol == 'O':
                self.master.after(800, self.ai_turn)  # Tăng delay để người chơi theo dõi

    def update_status_label(self):
        """Cập nhật label trạng thái"""
        if self.game_mode == "ai" and self.current_player_symbol == 'O':
            player_name = "🤖 AI"
        else:
            player_name = self.player_names[self.current_player_symbol]
            
        self.status_label.config(text=f"🎯 Lượt của: {player_name} ({self.current_player_symbol})")

    def ai_turn(self):
        """Lượt chơi của AI"""
        if self.game_over:
            return
        
        self.status_label.config(text="🤖 AI đang suy nghĩ...")
        self.master.update()
        
        row, col = ai.get_best_move(self.board, self.current_player_symbol, self.win_length, self.is_blocking_rule_active)
        if row is not None:
            if b.make_move(self.board, row, col, self.current_player_symbol):
                self.draw_board()
                self.check_game_status(row, col)

    def show_reset_options(self):
        """Hiển thị dialog chọn loại reset"""
        reset_window = tk.Toplevel(self.master)
        reset_window.title("🔧 Tùy chọn Reset")
        reset_window.geometry("350x250")
        reset_window.configure(bg='#ecf0f1')
        reset_window.transient(self.master)
        reset_window.grab_set()
        
        # Center window
        reset_window.update_idletasks()
        x = (reset_window.winfo_screenwidth() // 2) - (175)
        y = (reset_window.winfo_screenheight() // 2) - (125)
        reset_window.geometry(f'350x250+{x}+{y}')
        
        main_frame = tk.Frame(reset_window, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="🔧 Chọn loại Reset",
            font=("Arial", 14, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Checkboxes for reset options
        reset_settings_var = tk.BooleanVar(value=False)
        reset_stats_var = tk.BooleanVar(value=False)
        
        settings_frame = tk.Frame(main_frame, bg='#ecf0f1')
        settings_frame.pack(pady=10, fill=tk.X)
        
        settings_check = tk.Checkbutton(
            settings_frame,
            text="⚙️ Cài đặt lại Game",
            variable=reset_settings_var,
            font=("Arial", 11),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        settings_check.pack(anchor='w')
        
        settings_info = tk.Label(
            settings_frame,
            text="   (Mở dialog để tự chỉnh độ dài thắng, luật chặn, độ khó AI)",
            font=("Arial", 9),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        settings_info.pack(anchor='w')
        
        stats_frame = tk.Frame(main_frame, bg='#ecf0f1')
        stats_frame.pack(pady=10, fill=tk.X)
        
        stats_check = tk.Checkbutton(
            stats_frame,
            text="📊 Reset Thống kê",
            variable=reset_stats_var,
            font=("Arial", 11),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        stats_check.pack(anchor='w')
        
        stats_info = tk.Label(
            stats_frame,
            text="   (Số trận thắng/thua/hòa)",
            font=("Arial", 9),
            bg='#ecf0f1',
            fg='#7f8c8d'
        )
        stats_info.pack(anchor='w')
        
        # Current values info
        current_info = tk.LabelFrame(
            main_frame,
            text="📋 Giá trị hiện tại",
            font=("Arial", 10, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        current_info.pack(pady=10, fill=tk.X)
        
        current_settings_text = f"Cài đặt: Độ dài {self.win_length}, Luật chặn {'Bật' if self.is_blocking_rule_active else 'Tắt'}"
        if hasattr(self, 'ai_difficulty'):
            current_settings_text += f", AI {self.ai_difficulty}"
        
        tk.Label(
            current_info,
            text=current_settings_text,
            font=("Arial", 9),
            bg='#ecf0f1',
            fg='#34495e',
            wraplength=300
        ).pack(pady=2)
        
        current_stats_text = f"Thống kê: X:{self.stats['X']} | O:{self.stats['O']} | Hòa:{self.stats['Draw']}"
        tk.Label(
            current_info,
            text=current_stats_text,
            font=("Arial", 9),
            bg='#ecf0f1',
            fg='#34495e'
        ).pack(pady=2)
        
        def execute_reset():
            reset_settings = reset_settings_var.get()
            reset_stats = reset_stats_var.get()
            
            if not reset_settings and not reset_stats:
                messagebox.showwarning("⚠️ Cảnh báo", "Vui lòng chọn ít nhất một tùy chọn để reset!")
                return
            
            # Confirm dialog
            confirm_msg = "Bạn có chắc muốn reset:\n"
            if reset_settings:
                confirm_msg += "• Cài đặt game\n"
            if reset_stats:
                confirm_msg += "• Thống kê\n"
            confirm_msg += "?"
            
            if messagebox.askyesno("🤔 Xác nhận", confirm_msg):
                reset_window.destroy()  # Đóng dialog reset trước
                
                if reset_settings:
                    self.reset_game_settings()
                if reset_stats:
                    self.reset_statistics()
                    
                # Show success message chỉ cho reset stats
                if reset_stats and not reset_settings:
                    messagebox.showinfo("🎉 Thành công", "✅ Đã reset thống kê thành công!")
        
        # Buttons
        btn_frame = tk.Frame(main_frame, bg='#ecf0f1')
        btn_frame.pack(pady=15)
        
        tk.Button(
            btn_frame,
            text="✅ Reset",
            command=execute_reset,
            font=("Arial", 11, "bold"),
            bg='#e74c3c',
            fg='white',
            width=10,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame,
            text="❌ Hủy",
            command=reset_window.destroy,
            font=("Arial", 11, "bold"),
            bg='#95a5a6',
            fg='white',
            width=10,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)

    def reset_game_settings(self):
        """Mở dialog để người chơi tự cài đặt lại"""
        # Mở dialog cài đặt để người chơi tự chỉnh
        self.open_settings_dialog_mid_game()

    def open_settings_dialog_mid_game(self):
        """Mở dialog cài đặt khi đang chơi dở"""
        settings_window = tk.Toplevel(self.master)
        settings_window.title("⚙️ Cài đặt Game")
        settings_window.geometry("400x350")
        settings_window.configure(bg='#ecf0f1')
        settings_window.transient(self.master)
        settings_window.grab_set()
        
        # Center the settings window
        settings_window.update_idletasks()
        x = (settings_window.winfo_screenwidth() // 2) - (200)
        y = (settings_window.winfo_screenheight() // 2) - (175)
        settings_window.geometry(f'400x350+{x}+{y}')
        
        main_frame = tk.Frame(settings_window, bg='#ecf0f1')
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        # Title
        title_label = tk.Label(
            main_frame,
            text="⚙️ Cài đặt lại Game",
            font=("Arial", 14, "bold"),
            bg='#ecf0f1',
            fg='#2c3e50'
        )
        title_label.pack(pady=10)
        
        # Warning message
        warning_label = tk.Label(
            main_frame,
            text="⚠️ Thay đổi cài đặt sẽ bắt đầu game mới!",
            font=("Arial", 10),
            bg='#ecf0f1',
            fg='#e74c3c'
        )
        warning_label.pack(pady=5)
        
        # Win length setting
        tk.Label(main_frame, text="🎯 Độ dài để thắng:", font=("Arial", 12, "bold"), bg='#ecf0f1').pack(pady=5)
        win_length_var = tk.IntVar(value=self.win_length)
        win_length_scale = tk.Scale(
            main_frame, 
            from_=3, 
            to=10, 
            orient=tk.HORIZONTAL,
            variable=win_length_var,
            font=("Arial", 10)
        )
        win_length_scale.pack(pady=5)
        
        # Blocking rule setting
        blocking_var = tk.BooleanVar(value=self.is_blocking_rule_active)
        blocking_checkbox = tk.Checkbutton(
            main_frame, 
            text="🚫 Áp dụng luật chặn 2 đầu", 
            variable=blocking_var,
            font=("Arial", 11),
            bg='#ecf0f1'
        )
        blocking_checkbox.pack(pady=10)
        
        # AI difficulty (only for AI mode)
        difficulty_var = None
        if self.game_mode == "ai":
            tk.Label(main_frame, text="🤖 Độ khó AI:", font=("Arial", 12, "bold"), bg='#ecf0f1').pack(pady=(20,5))
            difficulty_var = tk.StringVar(value=getattr(self, 'ai_difficulty', 'Medium'))
            difficulty_combo = ttk.Combobox(
                main_frame, 
                textvariable=difficulty_var,
                values=["Easy", "Medium", "Hard"],
                state="readonly",
                font=("Arial", 10)
            )
            difficulty_combo.pack(pady=5)
        
        def apply_new_settings():
            try:
                # Cập nhật cài đặt mới
                self.win_length = win_length_var.get()
                self.is_blocking_rule_active = blocking_var.get()
                if self.game_mode == "ai" and difficulty_var:
                    self.ai_difficulty = difficulty_var.get()
                
                settings_window.destroy()
                
                # Cập nhật hiển thị thông tin cài đặt
                self.settings_info.config(
                    text=f"⚙️ Cài đặt: Độ dài thắng: {self.win_length}, Luật chặn: {'Bật' if self.is_blocking_rule_active else 'Tắt'}"
                )
                
                # Bắt đầu game mới với cài đặt mới
                messagebox.showinfo("✅ Thành công", "Cài đặt đã được cập nhật!\nGame mới sẽ bắt đầu với cài đặt mới.")
                self.start_game()
                
            except Exception as e:
                messagebox.showerror("Lỗi", f"Có lỗi xảy ra: {str(e)}")
        
        # Buttons
        btn_frame = tk.Frame(main_frame, bg='#ecf0f1')
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame, 
            text="✅ Áp dụng", 
            command=apply_new_settings,
            font=("Arial", 11, "bold"),
            bg='#27ae60',
            fg='white',
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame, 
            text="❌ Hủy", 
            command=settings_window.destroy,
            font=("Arial", 11, "bold"),
            bg='#e74c3c',
            fg='white',
            width=12,
            cursor='hand2'
        ).pack(side=tk.LEFT, padx=5)

    def reset_statistics(self):
        """Reset thống kê về 0"""
        self.stats = {'X': 0, 'O': 0, 'Draw': 0}
        self.update_stats_display()

    def new_game(self):
        """Bắt đầu game mới với cùng cài đặt"""
        self.start_game()
        
    def reset_game(self):
        """Reset về menu chính"""
        self.game_over = False
        self.board = b.create_board()
        self.current_player_symbol = 'X'
        self.player_names = {'X': 'Người chơi 1', 'O': 'Người chơi 2'}
        self.status_label.config(text="Vui lòng chọn chế độ chơi")
        self.mode_frame.pack(pady=20)
        if self.canvas:
            self.canvas.pack_forget()
        if self.control_frame:
            self.control_frame.pack_forget()

if __name__ == '__main__':
    root = tk.Tk()
    app = TicTacToeGUI(root)
    root.mainloop()