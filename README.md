# Caro-Game
Tập tành làm game cờ caro có giao diện đồ họa chứ AI cũng là AI cổ điển thôi ạ

# 🎮 Tic-Tac-Toe Advanced

## ✨ Tính năng nổi bật

### 🎯 **Gameplay Nâng cao**
- **Bàn cờ 15x15** thay vì 3x3 truyền thống
- **Độ dài thắng tùy chỉnh** từ 3-10 quân liên tiếp
- **Quy tắc chặn 2 đầu** - tính năng độc đáo và thử thách
- **2 chế độ chơi**: Người vs Người và Người vs AI

### 🤖 **AI Thông minh**
- Thuật toán Minimax với đánh giá vị trí tiên tiến
- 3 mức độ khó: Easy, Medium, Hard
- Khả năng tấn công và phòng thủ cân bằng
- Ưu tiên vị trí trung tâm và chiến lược

### 🎨 **Giao diện Đẹp mắt**
- **Modern UI** với Tkinter styling
- Hiệu ứng hover và gradient colors
- Dialog settings chuyên nghiệp
- Thống kê trận đấu chi tiết
- Responsive design

### ⚙️ **Tùy chỉnh Linh hoạt**
- Điều chỉnh độ dài thắng (3-10 quân)
- Bật/tắt quy tắc chặn 2 đầu
- Thay đổi độ khó AI
- Reset thống kê và cài đặt

## 🚀 Cài đặt & Chạy

### Yêu cầu hệ thống
- Python 3.7 hoặc cao hơn
- Tkinter (thường đi kèm với Python)


### Chạy từ source
```bash
# Không cần cài đặt thêm package nào, chỉ cần Python có Tkinter
python main.py
```

## 🎯 Cách chơi

### Quy tắc cơ bản
1. **Mục tiêu**: Tạo ra một hàng gồm N quân liên tiếp (N = độ dài thắng đã chọn)
2. **Hướng thắng**: Ngang, dọc, hoặc chéo
3. **Luân phiên**: Người chơi X đi trước, sau đó đến O

### Quy tắc chặn 2 đầu
- Khi **BẬT**: Hàng quân phải có ít nhất 1 đầu không bị chặn mới thắng
- Khi **TẮT**: Chỉ cần đủ số quân liên tiếp là thắng
- **Ví dụ**: `X-XXXXX-O` (bị chặn 2 đầu) vs `_XXXXX_` (không bị chặn)

### Chế độ chơi
- **👥 2 Người chơi**: Chơi cùng bạn bè trên cùng máy
- **🤖 Chơi với AI**: Thử thách bản thân với AI thông minh

## 📁 Cấu trúc dự án

```
tic-tac-toe-advanced/
├── main.py              # File chính, GUI và game controller
├── board.py             # Quản lý bàn cờ và logic cơ bản
├── game.py              # Logic kiểm tra thắng và đánh giá game
├── ai_player.py         # AI algorithm và strategy
├── gui.py               # Dialog chọn chế độ chơi (tùy chọn)
├── README.md            # Tài liệu này
├── LICENSE              # Giấy phép MIT
```

## 🧠 Thuật toán AI

### Minimax Algorithm
```python
def get_best_move(board, ai_symbol, win_length, is_blocking_rule_active):
    """
    AI Strategy:
    1. Thắng ngay lập tức nếu có thể
    2. Chặn đối thủ thắng
    3. Chọn nước đi có điểm đánh giá cao nhất
    """
```

### Đánh giá vị trí
- **Vị trí trung tâm**: Bonus điểm cao
- **Khả năng tấn công**: Số quân có thể nối tiếp
- **Khả năng phòng thủ**: Chặn đối thủ
- **Kiểm tra chặn 2 đầu**: Tuân thủ quy tắc game


## 🔮 Tính năng sắp tới

- [ ] **Network Multiplayer** - Chơi online với bạn bè
- [ ] **Tournament Mode** - Giải đấu với nhiều vòng
- [ ] **Replay System** - Xem lại các trận đấu
- [ ] **Opening Book** - AI học các nước mở đầu tối ưu
- [ ] **Sound Effects** - Âm thanh sống động
- [ ] **Themes** - Nhiều giao diện đẹp mắt
- [ ] **Save/Load Game** - Lưu và tải trận đấu
- [ ] **Undo/Redo** - Hoàn tác nước đi


  <i>Được tạo với ❤️ và Python</i>
</div>
