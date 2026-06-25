# ==========================================
# 1. KHỞI TẠO VÀ CÁC HÀM CỐT LÕI
# Trong Python, dùng luôn `list` làm Stack
# ==========================================

stack = []

# 1. PUSH: Thêm phần tử vào đỉnh Stack (Time: O(1))
stack.append(10)
stack.append(20)
stack.append(30)
# Trạng thái stack hiện tại: [10, 20, 30] (30 đang ở đỉnh)

# 2. POP: Lấy và xóa phần tử ở đỉnh Stack (Time: O(1))
# Lưu ý quan trọng: Luôn kiểm tra stack có rỗng không trước khi pop để tránh lỗi IndexError
if stack: # Tương đương if len(stack) > 0:
    top_item = stack.pop()  # Lấy 30 ra khỏi stack
    
# 3. PEEK / TOP: Xem phần tử ở đỉnh mà không xóa (Time: O(1))
if stack:
    current_top = stack[-1] # Lấy 20, stack vẫn là [10, 20]

# 4. IS_EMPTY: Kiểm tra Stack rỗng (Time: O(1))
is_empty = len(stack) == 0 # Trả về True/False

# ==========================================
# MẸO CHUYÊN SÂU (PRO TIP):
# Nếu cần hiệu suất cực cao và khắt khe về thời gian O(1) tuyệt đối
# (không bị khấu hao do cấp phát lại bộ nhớ như `list`), hãy dùng `deque`:
# ==========================================
from collections import deque
fast_stack = deque()
fast_stack.append(1)  # Push
fast_stack.pop()      # Pop


# ==========================================
# PATTERN 1: BẮT CẶP (Matching) / DẤU NGOẶC HỢP LỆ
# Ứng dụng: Kiểm tra cú pháp (Valid Parentheses), xử lý đường dẫn thư mục...
# Logic: Gặp dấu mở thì Push, gặp dấu đóng thì Pop ra kiểm tra xem có khớp không.
# ==========================================
def is_valid_parentheses(s):
    stack = []
    # Từ điển mapping dấu đóng với dấu mở tương ứng
    mapping = {")": "(", "}": "{", "]": "["}
    
    for char in s:
        if char in mapping: # Nếu là dấu ĐÓNG
            # Lấy phần tử trên cùng ra. Nếu stack rỗng, gán một giá trị tạm (ví dụ '#')
            top_element = stack.pop() if stack else '#'
            
            # Nếu dấu mở trên cùng không khớp với dấu đóng hiện tại -> Sai
            if mapping[char] != top_element:
                return False
        else: # Nếu là dấu MỞ
            stack.append(char)
            
    # Nếu duyệt xong mà stack rỗng tức là tất cả đều có cặp -> Đúng
    return not stack 


# ==========================================
# PATTERN 2: MONOTONIC STACK (Stack Đơn Điệu)
# Cực kỳ quan trọng: Dùng để giải bài toán "Next Greater Element" 
# (Tìm phần tử lớn hơn/nhỏ hơn tiếp theo trong mảng với Time O(n)).
# Logic: Giữ cho các phần tử trong stack luôn tăng dần hoặc giảm dần.
# ==========================================
def next_greater_element(arr):
    # Trả về mảng chứa phần tử lớn hơn tiếp theo của mỗi phần tử. 
    # Nếu không có, trả về -1.
    # Ví dụ: arr = [2, 1, 2, 4, 3] -> Kết quả: [4, 2, 4, -1, -1]
    
    res = [-1] * len(arr)
    stack = [] # Stack này sẽ CẤT GIỮ INDEX của các phần tử chưa tìm được "kẻ lớn hơn"
    
    for i in range(len(arr)):
        # Trong khi stack không rỗng VÀ phần tử hiện tại LỚN HƠN phần tử ở đỉnh stack
        while stack and arr[i] > arr[stack[-1]]:
            # Có nghĩa là phần tử hiện tại chính là "Next Greater Element" của đỉnh stack
            top_index = stack.pop()
            res[top_index] = arr[i]
            
        # Chưa tìm được kẻ lớn hơn cho phần tử hiện tại, cho index của nó vào stack chờ
        stack.append(i)
        
    return res


"""
3. Khi nào thì nên dùng Stack khi giải bài tập DSA?
Hãy nghĩ ngay đến Stack nếu đề bài có các đặc điểm sau:
Yêu cầu xử lý dữ liệu theo kiểu "quay lui" (Undo/Backtrack) trạng thái gần nhất vừa thực hiện.
Các bài toán liên quan đến chuỗi lồng nhau (như ({[]})).
Các bài toán tính toán biểu thức toán học (Ký pháp Ba Lan ngược - Reverse Polish Notation).
Đề bài yêu cầu tìm giá trị lớn hơn/nhỏ hơn gần nhất ở bên trái hoặc bên phải của một mảng 
"""