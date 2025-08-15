# File: game.py
from board import BOARD_SIZE

def check_win(board, row, col, player, win_length, is_blocking_rule_active):
    """
    Kiểm tra xem người chơi có thắng không sau khi đi tại (row, col).
    Có tính đến độ dài thắng và quy tắc chặn 2 đầu.
    """
    opponent = 'O' if player == 'X' else 'X'

    def count_and_check(r_step, c_step):
        count = 1
        blocked_ends = 0
        
        # Đếm và kiểm tra theo một hướng
        for i in range(1, win_length):
            r, c = row + i * r_step, col + i * c_step
            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
                count += 1
            else:
                if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == opponent:
                    blocked_ends += 1
                break
        
        # Đếm và kiểm tra theo hướng ngược lại
        for i in range(1, win_length):
            r, c = row - i * r_step, col - i * c_step
            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
                count += 1
            else:
                if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == opponent:
                    blocked_ends += 1
                break
        
        if count >= win_length:
            if is_blocking_rule_active:
                # Nếu có quy tắc chặn, phải có ít nhất 1 đầu không bị chặn
                return blocked_ends < 2
            else:
                # Nếu không có quy tắc chặn, chỉ cần đủ độ dài là thắng
                return True
        return False

    # Kiểm tra 4 hướng: ngang, dọc, chéo chính và chéo phụ
    if count_and_check(0, 1): return True  # Ngang
    if count_and_check(1, 0): return True  # Dọc
    if count_and_check(1, 1): return True  # Chéo chính (\)
    if count_and_check(1, -1): return True # Chéo phụ (/)
    
    return False