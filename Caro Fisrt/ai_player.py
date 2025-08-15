# File: ai_player.py
import random
from board import BOARD_SIZE
from game import check_win

def get_best_move(board, ai_symbol, win_length, is_blocking_rule_active):
    """
    Thuật toán AI cải thiện:
    1. Kiểm tra xem có nước đi nào giúp AI thắng ngay lập tức không.
    2. Nếu không, kiểm tra xem có nước đi nào chặn đối thủ thắng không.
    3. Nếu không, chọn một nước đi ngẫu nhiên.
    """
    player_symbol = 'X' if ai_symbol == 'O' else 'O'

    empty_cells = []
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == ' ':
                empty_cells.append((r, c))
    
    if not empty_cells:
        return None, None

    # 1. Tìm nước đi thắng của AI
    for row, col in empty_cells:
        board[row][col] = ai_symbol
        if check_win(board, row, col, ai_symbol, win_length, is_blocking_rule_active):
            board[row][col] = ' '  # Hoàn tác
            return row, col
        board[row][col] = ' '  # Hoàn tác

    # 2. Tìm nước đi chặn đối thủ
    for row, col in empty_cells:
        board[row][col] = player_symbol
        if check_win(board, row, col, player_symbol, win_length, is_blocking_rule_active):
            board[row][col] = ' '  # Hoàn tác
            return row, col
        board[row][col] = ' '  # Hoàn tác
    
    # 3. Chọn một nước đi ngẫu nhiên
    return random.choice(empty_cells)