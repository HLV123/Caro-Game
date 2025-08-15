# File: board.py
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

def is_full(board):
    """Kiểm tra xem bảng đã đầy chưa."""
    for row in board:
        if ' ' in row:
            return False
    return True