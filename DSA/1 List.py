# ==========================================
# 1. KHỞI TẠO VÀ TRUY XUẤT (Initialization & Access)
# ==========================================

# Khởi tạo mảng rỗng hoặc có sẵn phần tử  
arr = []
arr = [1, 2, 3, 4, 5]
arr_zeros = [0] * 10  # Tạo mảng 10 phần tử 0 (Time: O(n))

# Truy xuất phần tử qua chỉ số  
first_element = arr[0]
last_element = arr[-1]

# ==========================================
# 2. THÊM PHẦN TỬ (Insertion)
# ==========================================
arr.append(6)      # Thêm vào cuối mảng  
arr.insert(2, 99)  # Thêm vào vị trí index bất kỳ
arr.extend([7, 8]) # Nối mảng khác vào 


# ==========================================
# 3. XÓA PHẦN TỬ (Deletion)
# ==========================================
arr.pop()       # Xóa phần tử cuối cùng (Time: O(1))
arr.pop(2)      # Xóa phần tử tại vị trí index bất kỳ (Time: O(n))
arr.remove(99)  # Xóa theo giá trị đầu tiên tìm thấy (Time: O(n)), Báo lỗi ValueError nếu 99 không tồn tại

# ==========================================
# 4. TÌM KIẾM & DUYỆT (Searching & Traversal)
# ==========================================
# Duyệt lấy cả index và value  
for index, value in enumerate(arr):
    pass

is_exist = 3 in arr       # Kiểm tra tồn tại (Time: O(n))
index_of_3 = arr.index(3) # Tìm index của giá trị (Time: O(n))
sub_arr = arr[1:4]        # Lấy từ index 1 đến 3

# ==========================================
# PATTERN 1: TWO POINTERS (Hai con trỏ)
# Thường dùng cho mảng ĐÃ SORT hoặc cần dò từ 2 đầu.
# ==========================================
def reverse_array(arr):
    # Đảo ngược mảng với Time O(n), Space O(1)
    left, right = 0, len(arr) - 1
    while left < right:
        arr[left], arr[right] = arr[right], arr[left]
        left += 1
        right -= 1
    return arr

# ==========================================
# PATTERN 2: SLIDING WINDOW (Cửa sổ trượt)
# Thường dùng tìm mảng con liên tiếp (subarray) thỏa mãn điều kiện.
# ==========================================
def max_sum_subarray(arr, k):
    # Tìm tổng lớn nhất của mảng con liên tiếp có độ dài k (Time O(n))
    if len(arr) < k: return 0
    
    window_sum = sum(arr[:k])
    max_sum = window_sum
    
    for i in range(len(arr) - k):
        # Trượt cửa sổ: Trừ phần tử rớt lại, cộng phần tử mới vào
        window_sum = window_sum - arr[i] + arr[i + k]
        max_sum = max(max_sum, window_sum)
    return max_sum

# ==========================================
# PATTERN 3: PREFIX SUM (Mảng cộng dồn)
# Rất hữu ích khi cần tính tổng một đoạn mảng con nhiều lần.
# ==========================================
def build_prefix_sum(arr):
    # Xây dựng: Time O(n), Space O(n)
    prefix = [0] * (len(arr) + 1)
    for i in range(len(arr)):
        prefix[i + 1] = prefix[i] + arr[i]
    return prefix

def range_query(prefix, left, right):
    # Lấy tổng từ index 'left' đến 'right': Time O(1)
    return prefix[right + 1] - prefix[left]

# ==========================================
# MẢNG 2 CHIỀU (Matrix)
# ==========================================

rows, cols = 3, 4
# CÁCH KHỞI TẠO ĐÚNG (List Comprehension): Time O(rows * cols)
matrix = [[0 for _ in range(cols)] for _ in range(rows)]

# Tránh dùng: matrix = [[0] * cols] * rows 
# Lý do: Sẽ bị lỗi tham chiếu, thay đổi 1 dòng sẽ làm đổi tất cả các dòng.

# Duyệt mảng 2 chiều
for r in range(rows):
    for c in range(cols):
        val = matrix[r][c]