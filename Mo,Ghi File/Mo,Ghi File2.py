# Khu vực 1: Đọc file
file = open("data.txt", "r")
lines = file.readlines()
print(lines)
file.close()

# Khu vực 2: Ghi thêm vào file
file = open("data.txt", "a")
file.write("alo alo alo\n")
file.write("12345\n")
file.close()

# Khu vực 3: Đọc lại để kiểm tra
file = open("data.txt", "r")
content = file.read()
print(content)
file.close()