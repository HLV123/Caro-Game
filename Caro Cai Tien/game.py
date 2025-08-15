# File: game.py
from board import BOARD_SIZE

def check_win(board, row, col, player, win_length, is_blocking_rule_active):
    """
    Kiểm tra xem người chơi có thắng không sau khi đi tại (row, col).
    Có tính đến độ dài thắng và quy tắc chặn 2 đầu.
    Cải thiện: Tối ưu thuật toán kiểm tra thắng
    """
    opponent = 'O' if player == 'X' else 'X'

    def count_and_check_direction(r_step, c_step):
        """
        Đếm và kiểm tra một hướng cụ thể
        Trả về (số_quân_liên_tiếp, số_đầu_bị_chặn)
        """
        count = 1  # Bao gồm quân vừa đặt
        blocked_ends = 0
        
        # Đếm và kiểm tra theo hướng thuận
        consecutive_forward = 0
        for i in range(1, win_length):
            r, c = row + i * r_step, col + i * c_step
            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                if board[r][c] == player:
                    consecutive_forward += 1
                elif board[r][c] == opponent:
                    blocked_ends += 1
                    break
                else:  # Ô trống
                    break
            else:  # Ra ngoài biên
                blocked_ends += 1
                break
        
        count += consecutive_forward
        
        # Đếm và kiểm tra theo hướng ngược lại
        consecutive_backward = 0
        for i in range(1, win_length):
            r, c = row - i * r_step, col - i * c_step
            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE:
                if board[r][c] == player:
                    consecutive_backward += 1
                elif board[r][c] == opponent:
                    blocked_ends += 1
                    break
                else:  # Ô trống
                    break
            else:  # Ra ngoài biên
                blocked_ends += 1
                break
        
        count += consecutive_backward
        
        return count, blocked_ends

    # Kiểm tra 4 hướng: ngang, dọc, chéo chính và chéo phụ
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for r_step, c_step in directions:
        consecutive_count, blocked_count = count_and_check_direction(r_step, c_step)
        
        if consecutive_count >= win_length:
            if is_blocking_rule_active:
                # Với quy tắc chặn: cần ít nhất 1 đầu không bị chặn
                if blocked_count < 2:
                    return True
            else:
                # Không có quy tắc chặn: chỉ cần đủ độ dài
                return True
    
    return False


def evaluate_threat_level(board, row, col, player, win_length, is_blocking_rule_active):
    """
    Đánh giá mức độ đe dọa của một vị trí
    Trả về điểm số từ 0-100
    """
    if board[row][col] != ' ':
        return 0
    
    # Tạm thời đặt quân để đánh giá
    board[row][col] = player
    
    max_threat = 0
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]
    
    for r_step, c_step in directions:
        consecutive_count = count_consecutive_in_direction(board, row, col, player, r_step, c_step, win_length)
        
        # Tính mức đe dọa dựa trên số quân liên tiếp
        if consecutive_count >= win_length:
            if not is_blocking_rule_active or not is_completely_blocked(board, row, col, player, r_step, c_step, win_length):
                threat_level = 100  # Thắng ngay lập tức
            else:
                threat_level = 0    # Bị chặn hoàn toàn
        elif consecutive_count == win_length - 1:
            threat_level = 80   # Rất nguy hiểm
        elif consecutive_count == win_length - 2:
            threat_level = 40   # Đáng chú ý
        else:
            threat_level = consecutive_count * 5  # Tiềm năng cơ bản
        
        max_threat = max(max_threat, threat_level)
    
    board[row][col] = ' '  # Hoàn tác
    return max_threat


def count_consecutive_in_direction(board, row, col, player, r_step, c_step, max_count):
    """
    Đếm số quân liên tiếp trong một hướng từ vị trí cho trước
    """
    count = 1  # Bao gồm quân tại vị trí hiện tại
    
    # Đếm theo hướng thuận
    for i in range(1, max_count):
        r, c = row + i * r_step, col + i * c_step
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
            count += 1
        else:
            break
    
    # Đếm theo hướng ngược
    for i in range(1, max_count):
        r, c = row - i * r_step, col - i * c_step
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
            count += 1
        else:
            break
    
    return min(count, max_count)


def is_completely_blocked(board, row, col, player, r_step, c_step, win_length):
    """
    Kiểm tra xem một chuỗi có bị chặn hoàn toàn ở cả 2 đầu không
    """
    opponent = 'O' if player == 'X' else 'X'
    blocked_ends = 0
    
    # Tìm đầu thuận của chuỗi
    end_pos = row, col
    for i in range(win_length):
        r, c = row + i * r_step, col + i * c_step
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
            end_pos = r, c
        else:
            break
    
    # Kiểm tra ô sau đầu thuận
    next_r, next_c = end_pos[0] + r_step, end_pos[1] + c_step
    if (next_r < 0 or next_r >= BOARD_SIZE or next_c < 0 or next_c >= BOARD_SIZE or 
        board[next_r][next_c] == opponent):
        blocked_ends += 1
    
    # Tìm đầu ngược của chuỗi
    start_pos = row, col
    for i in range(win_length):
        r, c = row - i * r_step, col - i * c_step
        if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE and board[r][c] == player:
            start_pos = r, c
        else:
            break
    
    # Kiểm tra ô trước đầu ngược
    prev_r, prev_c = start_pos[0] - r_step, start_pos[1] - c_step
    if (prev_r < 0 or prev_r >= BOARD_SIZE or prev_c < 0 or prev_c >= BOARD_SIZE or 
        board[prev_r][prev_c] == opponent):
        blocked_ends += 1
    
    return blocked_ends >= 2


def find_winning_moves(board, player, win_length, is_blocking_rule_active):
    """
    Tìm tất cả các nước đi có thể thắng ngay lập tức
    """
    winning_moves = []
    
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == ' ':
                board[row][col] = player
                if check_win(board, row, col, player, win_length, is_blocking_rule_active):
                    winning_moves.append((row, col))
                board[row][col] = ' '  # Hoàn tác
    
    return winning_moves


def find_blocking_moves(board, player, win_length, is_blocking_rule_active):
    """
    Tìm tất cả các nước đi cần thiết để chặn đối thủ thắng
    """
    opponent = 'O' if player == 'X' else 'X'
    return find_winning_moves(board, opponent, win_length, is_blocking_rule_active)


def get_board_score(board, player, win_length, is_blocking_rule_active):
    """
    Tính điểm tổng thể của bàn cờ cho một người chơi
    """
    score = 0
    opponent = 'O' if player == 'X' else 'X'
    
    # Điểm cho các khả năng thắng
    for row in range(BOARD_SIZE):
        for col in range(BOARD_SIZE):
            if board[row][col] == ' ':
                # Điểm tấn công
                attack_score = evaluate_threat_level(board, row, col, player, win_length, is_blocking_rule_active)
                # Điểm phòng thủ
                defense_score = evaluate_threat_level(board, row, col, opponent, win_length, is_blocking_rule_active)
                
                score += attack_score + defense_score * 0.9  # Ưu tiên tấn công một chút
    
    return score