# ==========================================
# 1. KHỞI TẠO VÀ CÁC THAO TÁC CỐT LÕI
# Luôn sử dụng `deque` (Double-ended queue) từ thư viện `collections`
# ==========================================
from collections import deque

# Khởi tạo một Queue rỗng
queue = deque()

# 1. ENQUEUE: Thêm phần tử vào CUỐI hàng đợi (Time: O(1))
queue.append(10)
queue.append(20)
queue.append(30)
# Trạng thái hiện tại: [10, 20, 30] -> (10 ở đầu - Front, 30 ở cuối - Rear)

# 2. DEQUEUE: Lấy và xóa phần tử ở ĐẦU hàng đợi (Time: O(1))
# Lưu ý: Luôn kiểm tra queue có rỗng không trước khi popleft()
if queue:
    front_item = queue.popleft() # Lấy 10 ra, hàng đợi còn: [20, 30]
    print(f"Phần tử vừa ra khỏi hàng đợi: {front_item}")

# 3. PEEK / FRONT: Xem phần tử ở đầu hàng đợi mà không xóa (Time: O(1))
if queue:
    current_front = queue[0] # Lấy 20, hàng đợi vẫn giữ nguyên [20, 30]

# 4. IS_EMPTY & SIZE: Kiểm tra kích thước và độ rỗng (Time: O(1))
size = len(queue)
is_empty = len(queue) == 0


# ==========================================
# CẢNH BÁO SAI LẦM KINH ĐIỂN (PITFALL):
# Không dùng list làm Queue như dưới đây:
# ==========================================
bad_queue = []
bad_queue.append(1) # O(1)
bad_queue.pop(0)    # O(n) !!! Cực kỳ nguy hiểm vì Python phải dịch chuyển n-1 phần tử còn lại.


# ==========================================
# PATTERN 1: DUYỆT THEO CHIỀU RỘNG (BFS - Breadth-First Search)
# Ứng dụng: Tìm đường đi ngắn nhất trên đồ thị/ma trận, duyệt cây theo từng tầng (Level Order).
# ==========================================
def bfs_level_order(root):
    # Minh họa cấu trúc cây nhị phân duyệt theo tầng
    if not root:
        return []
        
    result = []
    queue = deque([root]) # Đưa nút gốc vào queue
    
    while queue:
        level_size = len(queue)
        current_level = []
        
        # Duyệt qua tất cả các nút thuộc tầng hiện tại
        for _ in range(level_size):
            node = queue.popleft() # Dequeue
            current_level.append(node.val)
            
            # Enqueue các con của nút hiện tại vào cuối hàng đợi cho tầng tiếp theo
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
                
        result.append(current_level)
    return result


# ==========================================
# PATTERN 2: MONOTONIC QUEUE (Hàng đợi đơn điệu)
# Cực kỳ nâng cao: Thường dùng giải bài "Sliding Window Maximum" (Tìm max của mọi cửa sổ cỡ k).
# Logic: Giữ cho các phần tử trong queue luôn giảm dần hoặc tăng dần.
# ==========================================
def max_sliding_window(nums, k):
    if not nums or k == 0: return []
    
    q = deque() # Lưu trữ INDEX của các phần tử
    res = []
    
    for i in range(len(nums)):
        # 1. Loại bỏ các chỉ số đã nằm ngoài cửa sổ hiện tại (bên trái)
        if q and q[0] < i - k + 1:
            q.popleft()
            
        # 2. Loại bỏ các phần tử nhỏ hơn nums[i] ở phía cuối queue vì chúng không còn cơ hội làm MAX
        while q and nums[q[-1]] < nums[i]:
            q.pop()
            
        # 3. Thêm index hiện tại vào queue
        q.append(i)
        
        # 4. Khi cửa sổ đã đủ kích thước k, phần tử đầu queue (q[0]) luôn là cực đại
        if i >= k - 1:
            res.append(nums[q[0]])
            
    return res

"""
3. Khi nào thì nghĩ đến Queue trong phòng thi DSA?
Khi đề bài yêu cầu xử lý dữ liệu theo cơ chế "đến trước, làm trước" (First come, First served) như mô phỏng hệ thống hàng đợi tin nhắn, hàng đợi in ấn.
Khi làm việc với Đồ thị (Graph) hoặc Cây (Tree) và cần tìm đường đi ngắn nhất (Shortest Path) hoặc duyệt theo từng tầng (BFS).
Khi cần thiết kế một bộ đệm dữ liệu (Buffer) có giới hạn kích thước (mẹo: deque(maxlen=3) sẽ tự động xóa phần tử cũ nhất khi hàng đợi bị đầy).
Để giúp bạn hình dung rõ hơn cách các phần tử di chuyển bên trong Hàng đợi (đặc biệt là sự khác biệt giữa hai đầu Front và Rear), bạn có thể tương tác trực tiếp với mô phỏng trực quan dưới đây:
"""