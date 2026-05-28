| Cách import               | Cách gọi        |
| ------------------------- | --------------- |
| `import array`            | `array.array()` |
| `from array import *`     | `array()`       |
| `from array import array` | `array()`       |                                                

==================================================================================================================================================================
                                                     # Các kiểu dữ liệu cơ bản
name = "Gemini"          # String (Chuỗi)
age = 25                 # Integer (Số nguyên)
height = 1.75            # Float (Số thực)
is_active = True         # Boolean (Đúng/Sai)

# Ép kiểu
age = 19
age_str = str(age)       # Chuyển số thành chuỗi

# Vòng lặp For 
thislist = ["apple", "banana", "cherry"]

for x in thislist:
    print(x)

for i in range(len(thislist)):
    print(thislist[i])

thislist = ["apple", "banana", "cherry"]
for index, value in enumerate(thislist):
    print(f"Vị trí {index} là {value}")
==================================================================================================================================================================
                                                    # List
# 1. append(): Thêm phần tử vào cuối
my_list = [1, 2, 3]
my_list.append(4)
print(my_list)         # [1, 2, 3, 4]


# 2. insert(i, x): Chèn phần tử x vào vị trí i
my_list = [1, 2, 3]
my_list.insert(1, 99)
print(my_list)     # [1, 99, 2, 3]


# 3. pop(i): Xóa và trả về phần tử tại vị trí i
my_list = [10, 20, 30, 40]
x = my_list.pop(2)
print(x)  # 30

# 4. remove(x): Xóa phần tử đầu tiên có giá trị x
my_list = [10, 20, 30, 20]
my_list.remove(20)
print(my_list)     # [10, 30, 20]


# 5. index(x): Tìm vị trí đầu tiên của phần tử có giá trị x
my_list = [5, 8, 2, 8]
pos = my_list.index(8)
print(pos)     # 1

# 6. sort(): Sắp xếp từ nhỏ tới lớn
my_list = [2, 4, 1, 3]
my_list.sort()
print(my_list)

# 7. reverse(): Đảo ngược thứ tự các phần tử
my_list = [1, 2, 3, 4]
my_list.reverse()
print(my_list)     # [4, 3, 2, 1]


# 8. tolist(): Chuyển array thành list
from array import *

arr = array('i', [1, 2, 3])
my_list = arr.tolist()
print(my_list)     # [1, 2, 3]
==================================================================================================================================================================
                                                   # Array
1. Khởi tạo mảng
import array as arr                    # Import thư viện array với tên viết tắt arr
my_array = arr.array('i', [10, 20])    # Tạo mảng số nguyên ('i') với dữ liệu ban đầu
float_array = arr.array('d', [1.5])    # Tạo mảng số thực ('d') với dữ liệu ban đầu

2. Thêm phần tử
my_array.append(50)                    # Thêm số 50 vào cuối mảng
my_array.insert(1, 15)                 # Chèn số 15 vào vị trí index 1
my_array.extend([60, 70])              # Thêm nhiều phần tử hoặc nguyên một list hoặc array khác vào cuối mảng cùng lúc

3. Xóa phần tử
my_array.remove(15)                    # Xóa phần tử có giá trị 15 đầu tiên tìm thấy
my_array.pop()                         # Xóa và trả về phần tử ở vị trí cuối cùng
my_array.pop(1)                        # Xóa và trả về phần tử ở vị trí index 1

4. Truy xuất và Cập nhật
print(my_array[0])                     # Lấy giá trị phần tử ở vị trí index 0
my_array[0] = 99                       # Thay đổi giá trị phần tử ở vị trí index 0 thành 99
sub_array = my_array[1:4]              # Cắt và tạo mảng mới từ index 1 đến index 3

5. Các thao tác tiện ích khác
my_array.index(40)                     # Tìm vị trí index của phần tử có giá trị 40
my_array.count(50)                     # Đếm số lần giá trị 50 xuất hiện trong mảng
my_array.reverse()                     # Đảo ngược thứ tự các phần tử trong mảng
my_array.tolist()                      # Chuyển đổi array thành list thông thường của Python

==================================================================================================================================================================
                                                # Lặt Vặt 
# Nhập số nguyên
so_nguyen = int(input("Nhập một số nguyên: "))

# Nhập/ Xuất
a = int(input("Nhập số a: "))
b = int(input("Nhập số b: "))
c = a + b
print(f"\nTổng của {a} và {b} là: {c}")        # Xuất có biến

''' Các tham số bổ trợ:
sep: Quy định ký tự ngăn cách giữa các giá trị (mặc định là khoảng trắng): print("01", "12", "2024", sep="-")  # 01-12-2024
end: Quy định ký tự kết thúc dòng (mặc định là ký tự xuống dòng): print("Hello", "World", end=" ")             # Hello World 
Định dạng chuỗi (f-string): Giúp chèn trực tiếp biến vào chuỗi: print(f"Kết quả là: {bien}") '''

# Độ dài chuỗi
a = "Hello, World"
print(len(a))   # 13

# if elif else
score = 85

if score >= 90:
    print("Xuất sắc")
elif score >= 80:
    print("Giỏi")
else:
    print("Khá/Trung bình")

# For
| ---- | ----------------------------- | ----------------------------- |
| 1    |  for i in range(n)            | lặp từ 0 → n-1                |
| 2    |  for i in range(a, b)         | lặp từ a → b-1                |
| 3    |  for i in range(a, b, step)   | lặp có bước nhảy              |
| 4    |  for x in list                | lặp qua từng phần tử          |
| 5    |  for i, x in enumerate(list)  | vừa lấy index vừa lấy giá trị |


# While
so = 1
while so <= 5:
    print(so)
    so = so + 1 # Tăng biến đếm để không bị lặp vô hạn

# Tìm Kiếm Chuỗi 
text = "Chào mừng bạn đến với Python."

index = text.find("Python")     # Sử dụng find()  
print(f"Vị trí: {index}")       # 22

pos = text.index("bạn")         # Sử dụng index()  
print(f"Vị trí: {pos}")         # 11 

''' Sự Khác Nhau
==> KHI KHÔNG TÌM THẤY: find() → trả về -1 || index() → báo lỗi '''

# Tìm Kiếm Nâng Cao
Toán tử in: Kiểm tra sự tồn tại nhanh chóng (trả về True/False)

if "Python" in "Hello Python":
    print("Tìm thấy!")
else: print("Không tìm thấy")


# String

# In Hoa/ In Thường
txt = "Hello"

txt = txt.upper()
print(txt)

# Xóa Khoảng Trắng Ở Đầu Và Cuối
a = " Hello, World! "
print(a.strip())              # "Hello, World!"


# Thay Thế Chuỗi
a = "Hello, World!"
print(a.replace("H", "J"))    # Jello, World!

# Split
a = "Hello, World!"
b = a.split(",")    # Biến b thành một danh sách (list) chứa các phần tử đã được tách ra dựa trên một ký tự chỉ định.    
print(b)        
==================================================================================================================================================================
                                                    # LIST
# List
1. Khởi tạo List
my_list = [10, 20, 30]                 # Khởi tạo List với các giá trị ban đầu
empty_list = []                        # Khởi tạo một List rỗng
list_from_tuple = list((1, 2, 3))      # Ép kiểu (chuyển đổi) cấu trúc khác thành List

2. Thêm phần tử
my_list.append(40)                     # Thêm số 40 vào cuối List
my_list.insert(1, 15)                  # Chèn số 15 vào vị trí index 1
my_list.extend([50, 60])               # Thêm nhiều phần tử vào cuối List cùng lúc

3. Xóa phần tử
my_list.remove(15)                     # Xóa phần tử có giá trị 15 đầu tiên tìm thấy
my_list.pop()                          # Xóa và trả về phần tử ở vị trí cuối cùng
my_list.pop(1)                         # Xóa và trả về phần tử ở vị trí index 1
my_list.clear()                        # Xóa toàn bộ các phần tử, làm rỗng List hoàn toàn

4. Truy xuất và Cập nhật
print(my_list[0])                      # Lấy giá trị phần tử ở vị trí index 0
my_list[0] = 99                        # Thay đổi giá trị phần tử ở vị trí index 0 thành 99
sub_list = my_list[1:4]                # Cắt và tạo List mới từ index 1 đến index 3

5. Các thao tác tiện ích khác
my_list.index(30)                      # Tìm vị trí index của phần tử có giá trị 30
my_list.count(20)                      # Đếm số lần giá trị 20 xuất hiện trong List
my_list.sort()                         # Sắp xếp các phần tử theo thứ tự tăng dần
my_list.sort(reverse=True)             # Sắp xếp các phần tử theo thứ tự giảm dần
my_list.reverse()                      # Đảo ngược thứ tự các phần tử hiện tại trong List
==================================================================================================================================================================
                                                  # Tuple
# Tuple
1. Khởi tạo Tuple
my_tuple = (10, 20, 30)                # Khởi tạo tuple với các phần tử có sẵn
single_tuple = (10,)                   # Tạo tuple chỉ có 1 phần tử (BẮT BUỘC phải có dấu phẩy)
no_bracket = 1, 2, 3                   # Khởi tạo tuple không cần dấu ngoặc đơn (packing)
tuple_from_list = tuple([1, 2, 3])     # Chuyển đổi một list thành tuple

2. Thêm phần tử (Gián tiếp)
# Tuple không có hàm append(), insert() hay extend(). Phải tạo tuple mới bằng cách nối (concatenation).
new_tuple = my_tuple + (40, 50)        # Nối phần tử mới vào và tạo thành một tuple hoàn toàn mới

3. Xóa phần tử
# Tuple không có hàm remove() hay pop() để xóa từng phần tử.
del my_tuple                           # Xóa hoàn toàn biến tuple này ra khỏi bộ nhớ

4. Truy xuất và Cập nhật
print(my_tuple[0])                     # Lấy giá trị phần tử ở vị trí index 0
sub_tuple = my_tuple[1:3]              # Cắt và tạo tuple mới từ index 1 đến index 2
# my_tuple[0] = 99                     # LỖI (TypeError): Tuple không cho phép gán/thay đổi giá trị trực tiếp

# Mẹo cập nhật dữ liệu gián tiếp:
temp_list = list(my_tuple)             # Chuyển tuple thành list tạm thời
temp_list[0] = 99                      # Thay đổi dữ liệu trên list
my_tuple = tuple(temp_list)            # Chuyển ngược lại thành tuple

5. Các thao tác tiện ích khác
my_tuple.index(20)                     # Tìm vị trí index của phần tử có giá trị 20
my_tuple.count(10)                     # Đếm số lần giá trị 10 xuất hiện trong tuple
a, b, c = my_tuple                     # Giải nén (unpacking): gán lần lượt các phần tử vào biến a, b, c
len(my_tuple)                          # Lấy tổng số lượng phần tử đang có trong tuple
==================================================================================================================================================================
                                            # Set 
# Set
1. Khởi tạo Set
my_set = {1, 2, 3}                     # Khởi tạo Set với các giá trị ban đầu
empty_set = set()                      # Khởi tạo Set rỗng (Lưu ý: dùng {} sẽ tạo ra Dict rỗng)
set_from_list = set([1, 2, 2, 3])      # Ép kiểu từ List (Tự động loại bỏ số 2 bị trùng, kết quả: {1, 2, 3})

2. Thêm phần tử
my_set.add(4)                          # Thêm một phần tử (số 4) vào Set
my_set.update([5, 6, 7])               # Thêm nhiều phần tử cùng lúc (từ một List, Tuple hoặc Set khác)

3. Xóa phần tử
my_set.remove(3)                       # Xóa số 3 (Sẽ báo lỗi KeyError nếu số 3 không tồn tại)
my_set.discard(10)                     # Xóa số 10 (An toàn: Không báo lỗi nếu số 10 không tồn tại)
my_set.pop()                           # Xóa và trả về một phần tử NGẪU NHIÊN (vì Set không có thứ tự)
my_set.clear()                         # Xóa toàn bộ các phần tử, làm rỗng Set hoàn toàn

4. Các phép toán tập hợp (Điểm mạnh nhất của Set)

Giả sử ta có: set_A = {1, 2, 3} và set_B = {3, 4, 5}

set_A.union(set_B)                     # Phép Hợp (Lấy tất cả, không trùng): {1, 2, 3, 4, 5}
set_A.intersection(set_B)              # Phép Giao (Chỉ lấy phần tử chung): {3}
set_A.difference(set_B)                # Phép Trừ (Có trong A nhưng không có trong B): {1, 2}
set_A.symmetric_difference(set_B)      # Phép Trừ đối xứng (Lấy phần tử không chung của cả 2): {1, 2, 4, 5}

5. Các thao tác tiện ích khác
print(2 in my_set)                     # Kiểm tra xem số 2 có nằm trong Set không (Trả về True/False - tốc độ cực nhanh)
print(len(my_set))                     # Đếm tổng số lượng phần tử đang có trong Set

# 💡 LƯU Ý: Set KHÔNG có các lệnh như my_set.index(), my_set.count(), hay my_set.sort() vì nó không có thứ tự và không chứa phần tử trùng lặp.
==================================================================================================================================================================
                                                   # Dict
1. Khởi tạo Dict
my_dict = {"id": 1, "name": "An"}      # Khởi tạo Dict với các cặp Key-Value ban đầu
empty_dict = {}                        # Khởi tạo một Dict rỗng
dict_from_list = dict([("a", 1)])      # Ép kiểu từ danh sách chứa các Tuple

2. Thêm và Cập nhật phần tử
my_dict["age"] = 25                    # Thêm cặp Key "age" với Value 25 (nếu chưa có)
my_dict["name"] = "Bình"               # Cập nhật Value của Key "name" đang có sẵn thành "Bình"
my_dict.update({"role": "admin"})      # Thêm hoặc cập nhật nhiều cặp Key-Value cùng lúc

3. Xóa phần tử
my_dict.pop("age")                     # Xóa Khóa "age" và trả về Giá trị của nó (Báo lỗi nếu không có)
my_dict.popitem()                      # Xóa và trả về cặp Key-Value được thêm vào cuối cùng
del my_dict["id"]                      # Xóa Khóa "id" (Báo lỗi nếu Khóa không tồn tại)
my_dict.clear()                        # Xóa toàn bộ các phần tử, làm rỗng Dict hoàn toàn

4. Truy xuất dữ liệu
print(my_dict["name"])                 # Lấy Giá trị của Khóa "name" (Báo lỗi KeyError nếu không tồn tại)
my_dict.get("age")                     # Lấy Giá trị an toàn (Trả về None nếu không tồn tại, KHÔNG báo lỗi)
my_dict.get("age", 0)                  # Lấy Giá trị, nếu không có Khóa "age" thì trả về giá trị mặc định là 0

5. Các thao tác tiện ích khác
my_dict.keys()                         # Lấy danh sách tất cả các Khóa (Keys) đang có trong Dict
my_dict.values()                       # Lấy danh sách tất cả các Giá trị (Values) đang có trong Dict
my_dict.items()                        # Lấy danh sách các cặp (Key, Value), thường dùng cho vòng lặp for
print("name" in my_dict)               # Kiểm tra xem Khóa "name" có tồn tại trong Dict hay không (Trả về True/False)
