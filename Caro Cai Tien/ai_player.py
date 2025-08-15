# File: ai_player.py
import random
from board import BOARD_SIZE
from game import check_win

def evaluate_position(board, row, col, symbol, win_length, is_blocking_rule_active):
    """
    Đánh giá giá trị của một vị trí dựa trên:
    - Số quân liên tiếp có thể tạo được
    - Khả năng tấn công và phòng thủ
    - Vị trí trung tâm
    """
    if board[row][col] != ' ':
        return -1000  # Vị trí đã bị chiếm
    
    score = 0
    center = BOARD_SIZE // 2
    
    # Bonus cho vị trí trung tâm
    distance_from_center = abs(row - center) + abs(col - center)
    score += (BOARD_SIZE - distance_from_center) * 2
    
    # Tạm thời đặt quân để đánh giá
    board[row][col] = symbol
    
    # Đánh giá theo 4 hướng
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for dr, dc in directions:
        # Đếm quân liên tiếp
        consecutive = count_consecutive(board, row, col, symbol, dr, dc, win_length)
        
        # Tính điểm dựa trên số quân liên tiếp
        if consecutive >= win_length:
            if not is_blocking_rule_active or not is_blocked_both_ends(board, row, col, symbol, dr, dc, win_length):
                score += 10000  # Thắng ngay lập tức
        elif consecutive == win_length - 1:
            score += 1000  # Gần thắng
        elif consecutive == win_length - 2:
            score += 100   # Có tiềm năng
        else:
            score += consecutive * 10
    
    board[row][col] = ' '  # Hoàn tác
    return score

def count_consecutive(board, row, col, symbol, dr, dc, max_count):
    """Đếm số quân liên tiếp trong một hướng"""
    count = 1  # Bao gồm quân vừa đặt
    
    # Đếm theo hướng thuận
    for i in range(1, max_count):
        r, c = row + i * dr, col + i * dc
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == symbol:
            count += 1
        else:
            break
    
    # Đếm theo hướng ngược
    for i in range(1, max_count):
        r, c = row - i * dr, col - i * dc
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == symbol:
            count += 1
        else:
            break
    
    return min(count, max_count)

def is_blocked_both_ends(board, row, col, symbol, dr, dc, win_length):
    """Kiểm tra xem có bị chặn cả 2 đầu không"""
    opponent = 'X' if symbol == 'O' else 'O'
    blocked_ends = 0
    
    # Kiểm tra đầu thuận
    end_r = row + win_length * dr
    end_c = col + win_length * dc
    if (end_r < 0 or end_r >= BOARD_SIZE or end_c < 0 or end_c >= BOARD_SIZE or 
        board[end_r][end_c] == opponent):
        blocked_ends += 1
    
    # Kiểm tra đầu ngược
    end_r = row - win_length * dr
    end_c = col - win_length * dc
    if (end_r < 0 or end_r >= BOARD_SIZE or end_c < 0 or end_c >= BOARD_SIZE or 
        board[end_r][end_c] == opponent):
        blocked_ends += 1
    
    return blocked_ends >= 2

def get_best_move(board, ai_symbol, win_length, is_blocking_rule_active):
    """
    AI cải thiện với thuật toán minimax đơn giản:
    1. Thắng ngay lập tức
    2. Chặn đối thủ thắng
    3. Chọn nước đi có điểm cao nhất
    """
    player_symbol = 'X' if ai_symbol == 'O' else 'O'
    
    empty_cells = []
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == ' ':
                empty_cells.append((r, c))
    
    if not empty_cells:
        return None, None
    
    # 1. Kiểm tra thắng ngay lập tức
    for row, col in empty_cells:
        board[row][col] = ai_symbol
        if check_win(board, row, col, ai_symbol, win_length, is_blocking_rule_active):
            board[row][col] = ' '
            return row, col
        board[row][col] = ' '
    
    # 2. Chặn đối thủ thắng
    for row, col in empty_cells:
        board[row][col] = player_symbol
        if check_win(board, row, col, player_symbol, win_length, is_blocking_rule_active):
            board[row][col] = ' '
            return row, col
        board[row][col] = ' '
    
    # 3. Chọn nước đi tốt nhất dựa trên đánh giá
    best_moves = []
    best_score = -float('inf')
    
    for row, col in empty_cells:
        # Đánh giá cho AI
        ai_score = evaluate_position(board, row, col, ai_symbol, win_length, is_blocking_rule_active)
        
        # Đánh giá cho đối thủ (để phòng thủ)
        player_score = evaluate_position(board, row, col, player_symbol, win_length, is_blocking_rule_active)
        
        # Tổng điểm = điểm tấn công + điểm phòng thủ
        total_score = ai_score + player_score * 0.8  # Ưu tiên tấn công hơn phòng thủ một chút
        
        if total_score > best_score:
            best_score = total_score
            best_moves = [(row, col)]
        elif total_score == best_score:
            best_moves.append((row, col))
    
    # Nếu có nhiều nước đi tốt nhất, chọn ngẫu nhiên
    if best_moves:
        return random.choice(best_moves)
    
    return random.choice(empty_cells)