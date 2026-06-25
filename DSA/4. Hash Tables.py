# ==========================================
# 1. DICTIONARY (Cặp Key-Value)
# Ứng dụng: Lưu trữ thông tin có tính ánh xạ, từ điển, đếm tần suất.
# ==========================================

# Khởi tạo
my_dict = {} # Hoặc my_dict = dict()
student_grades = {"Alice": 9.5, "Bob": 8.0}

# 1. THÊM / CẬP NHẬT (Time: O(1))
student_grades["Charlie"] = 7.5 # Thêm mới
student_grades["Alice"] = 10.0  # Cập nhật (vì Key phải là duy nhất)

# 2. TRUY XUẤT (Time: O(1))
alice_grade = student_grades["Alice"]
# Dùng get() để tránh lỗi KeyError nếu Key không tồn tại:
david_grade = student_grades.get("David", "Không tìm thấy") # Trả về "Không tìm thấy"

# 3. KIỂM TRA TỒN TẠI (Time: O(1))
is_bob_here = "Bob" in student_grades # Trả về True

# 4. XÓA (Time: O(1))
del student_grades["Charlie"]
popped_value = student_grades.pop("Bob") # Xóa và lấy ra giá trị

# 5. DUYỆT BẢNG BĂM (Time: O(n))
for key, value in student_grades.items():
    pass
    
# ==========================================
# 2. SET (Chỉ lưu Key, không có Value)
# Ứng dụng: Loại bỏ phần tử trùng lặp, kiểm tra tồn tại siêu tốc.
# ==========================================

my_set = set()
my_set = {1, 2, 3, 3, 4} # Kết quả thực tế: {1, 2, 3, 4} (tự động bỏ trùng)

my_set.add(5)       # Thêm: O(1)
my_set.remove(2)    # Xóa: O(1)
is_exist = 3 in my_set # Kiểm tra: O(1)


# ==========================================
# PATTERN 1: BÀI TOÁN TWO SUM (Tìm cặp số)
# Bài toán kinh điển nhất của Hash Table.
# Đề bài: Tìm 2 số trong mảng có tổng bằng 'target'. Trả về index của chúng.
# ==========================================
def two_sum(nums, target):
    # Dictionary lưu trữ theo dạng: {giá_trị_phần_tử: index_của_nó}
    num_map = {} 
    
    for i, num in enumerate(nums):
        complement = target - num # Số cần tìm để ghép cặp
        
        # Kiểm tra xem "kẻ bù trừ" này đã xuất hiện trước đó chưa (O(1))
        if complement in num_map:
            return [num_map[complement], i]
            
        # Nếu chưa, lưu số hiện tại vào từ điển để các số sau tìm kiếm
        num_map[num] = i
        
    return []

# ==========================================
# PATTERN 2: FREQUENCY COUNTING (Đếm tần suất)
# ==========================================
def find_most_frequent(arr):
    freq_map = {}
    for item in arr:
        # Nếu item đã có thì cộng 1, chưa có thì gán mặc định là 0 rồi cộng 1
        freq_map[item] = freq_map.get(item, 0) + 1
        
    # Tìm phần tử có số lần xuất hiện nhiều nhất
    max_freq = 0
    most_freq_item = None
    for item, count in freq_map.items():
        if count > max_freq:
            max_freq = count
            most_freq_item = item
            
    return most_freq_item

# MẸO CHUYÊN SÂU: Trong Python, có thể dùng `collections.Counter` cho nhanh
from collections import Counter
def find_most_frequent_pro(arr):
    counts = Counter(arr) # Tự động tạo bảng băm đếm tần suất
    return counts.most_common(1)[0][0] # Lấy phần tử phổ biến nhất

# ==========================================
# PATTERN 3: GROUPING ANAGRAMS (Nhóm các từ đảo chữ)
# Kỹ thuật: Dùng một chuỗi đã được "chuẩn hóa" làm Key để nhóm các giá trị.
# ==========================================
from collections import defaultdict

def group_anagrams(strs):
    # defaultdict tự động khởi tạo Value là một list rỗng nếu Key chưa tồn tại
    anagram_map = defaultdict(list) 
    
    for s in strs:
        # Sắp xếp các chữ cái để làm Key (vd: "eat", "tea", "ate" -> chung key là "aet")
        sorted_str = "".join(sorted(s)) 
        anagram_map[sorted_str].append(s)
        
    return list(anagram_map.values())