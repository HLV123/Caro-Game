# File: board.py
import copy

BOARD_SIZE = 15

def create_board():
    """Tạo một bảng Tic-Tac-Toe 15x15 trống."""
    return [[' ' for _ in range(BOARD_SIZE)] for _ in range(BOARD_SIZE)]

def is_valid_move(board, row, col):
    """Kiểm tra xem nước đi có hợp lệ không."""
    return 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE and board[row][col] == ' '

def make_move(board, row, col, player):
    """Thực hiện một nước đi trên bảng."""
    if is_valid_move(board, row, col):
        board[row][col] = player
        return True
    return False

def undo_move(board, row, col):
    """Hoàn tác một nước đi."""
    if 0 <= row < BOARD_SIZE and 0 <= col < BOARD_SIZE:
        board[row][col] = ' '
        return True
    return False

def is_full(board):
    """Kiểm tra xem bảng đã đầy chưa."""
    for row in board:
        if ' ' in row:
            return False
    return True

def get_empty_cells(board):
    """Lấy danh sách tất cả các ô trống."""
    empty_cells = []
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] == ' ':
                empty_cells.append((r, c))
    return empty_cells

def get_adjacent_cells(board, distance=2):
    """
    Lấy danh sách các ô trống gần với các quân đã đặt.
    Tối ưu AI bằng cách chỉ xem xét các nước đi có ý nghĩa.
    """
    if is_empty_board(board):
        # Nếu bàn cờ trống, trả về vị trí trung tâm
        center = BOARD_SIZE // 2
        return [(center, center)]
    
    adjacent_cells = set()
    
    for r in range(BOARD_SIZE):
        for c in range(BOARD_SIZE):
            if board[r][c] != ' ':  # Nếu có quân cờ
                # Thêm các ô xung quanh trong bán kính distance
                for dr in range(-distance, distance + 1):
                    for dc in range(-distance, distance + 1):
                        new_r, new_c = r + dr, c + dc
                        if (0 <= new_r < BOARD_SIZE and 
                            0 <= new_c < BOARD_SIZE and 
                            board[new_r][new_c] == ' '):
                            adjacent_cells.add((new_r, new_c))
    
    return list(adjacent_cells)

def is_empty_board(board):
    """Kiểm tra xem bàn cờ có hoàn toàn trống không."""
    for row in board:
        for cell in row:
            if cell != ' ':
                return False
    return True

def copy_board(board):
    """Tạo một bản copy của bàn cờ."""
    return copy.deepcopy(board)

def print_board(board):
    """In bàn cờ ra console (để debug)."""
    print("   " + " ".join([f"{i:2d}" for i in range(BOARD_SIZE)]))
    for i, row in enumerate(board):
        print(f"{i:2d} " + " ".join([f" {cell}" for cell in row]))

def get_board_hash(board):
    """
    Tạo hash cho bàn cờ để cache kết quả tính toán.
    Hữu ích cho thuật toán minimax với memoization.
    """
    return hash(tuple(tuple(row) for row in board))

def count_pieces(board):
    """
    Đếm số quân cờ của mỗi người chơi.
    Trả về dictionary với key là ký hiệu người chơi và value là số lượng.
    """
    count = {'X': 0, 'O': 0, ' ': 0}
    for row in board:
        for cell in row:
            count[cell] += 1
    return count

def get_board_center_region(board, radius=3):
    """
    Lấy vùng trung tâm của bàn cờ.
    Hữu ích cho việc đánh giá vị trí và ưu tiên vùng trung tâm.
    """
    center = BOARD_SIZE // 2
    center_cells = []
    
    for r in range(max(0, center - radius), min(BOARD_SIZE, center + radius + 1)):
        for c in range(max(0, center - radius), min(BOARD_SIZE, center + radius + 1)):
            center_cells.append((r, c))
    
    return center_cells

def is_corner_position(row, col):
    """Kiểm tra xem vị trí có phải là góc bàn cờ không."""
    return ((row == 0 or row == BOARD_SIZE - 1) and 
            (col == 0 or col == BOARD_SIZE - 1))

def is_edge_position(row, col):
    """Kiểm tra xem vị trí có phải là cạnh bàn cờ không."""
    return (row == 0 or row == BOARD_SIZE - 1 or 
            col == 0 or col == BOARD_SIZE - 1)

def get_distance_from_center(row, col):
    """Tính khoảng cách Manhattan từ vị trí đến trung tâm bàn cờ."""
    center = BOARD_SIZE // 2
    return abs(row - center) + abs(col - center)

def get_strategic_positions():
    """
    Trả về các vị trí chiến lược trên bàn cờ.
    Bao gồm trung tâm và các vị trí quan trọng khác.
    """
    center = BOARD_SIZE // 2
    strategic_positions = [
        (center, center),  # Trung tâm chính
        (center - 1, center), (center + 1, center),  # Trung tâm dọc
        (center, center - 1), (center, center + 1),  # Trung tâm ngang
        (center - 1, center - 1), (center - 1, center + 1),  # Trung tâm chéo
        (center + 1, center - 1), (center + 1, center + 1)
    ]
    
    # Lọc các vị trí hợp lệ
    return [(r, c) for r, c in strategic_positions 
            if 0 <= r < BOARD_SIZE and 0 <= c < BOARD_SIZE]