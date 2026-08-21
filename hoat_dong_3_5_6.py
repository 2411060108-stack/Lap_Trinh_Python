# Bài 3.1: Bài 3.1 – Soi lỗi đặt tên
# Cho danh sách định danh, sinh viên xác định định danh nào hợp lệ, định danh nào sai và giải thích lý do:
# 1diem gia-tri _tam_thoi Diem_TB
# class so_luong MAX_SPEED
# 2024_data tong$ sinhVien1

# 1. 1diem => bắt đầu bằng số => sai.
# 2. gia-tri => chứa dấu gạch ngang (-) => sai.
# 3. _tam_thoi: Hợp lệ.
# 4. Diem_TB: Hợp lệ về cú pháp nhưng chưa đúng chuẩn PEP8.
# 5. class => Sai vì là từ khóa của Python.
# 6. so_luong => hợp lệ vì đúng chuẩn snake_case.
# 7. MAX_SPEED: Hợp lệ vì đúng kiểu đặt tên hằng số.
# 8. diemTB: Hợp lệ về cú pháp nhưng chưa đúng chuẩn PEP8.
# 9. 2024_data => bắt đầu bằng số => sai.
# 10. tong$ => chứa ký tự đặc biệt $ => sai.
# 11. sinhVien1: Hợp lệ về cú pháp nhưng chưa đúng chuẩn PEP8.

# Bài 3.2 - Áp dụng PEP8

ten = "Nguyen Van A"
diem_toan = 8.5
diem_van = 7.0
so_luong_mon_hoc = 2
MUC_LUONG_TOI_THIEU = 5000000

print("Tên:", ten)
print("Điểm Toán:", diem_toan)
print("Điểm Văn:", diem_van)
print("Số lượng môn học:", so_luong_mon_hoc)
print("Mức lương tối thiểu:", MUC_LUONG_TOI_THIEU)

# Hoạt động 5 - Bài 5.1: Toán tử số học

a = 17
b = 5

print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)
print("a // b =", a // b)
print("a % b =", a % b)
print("a ** b =", a ** b)

# a / b: phép chia thông thường, kết quả là số thực.
# 17 / 5 = 3.4

# a // b: phép chia lấy phần nguyên.
# 17 // 5 = 3

# a % b: phép chia lấy phần dư.
# 17 % 5 = 2

# a ** b: phép lũy thừa.
# 17 ** 5 = 1419857

# Bài 5.2: Toán tử so sánh & logic

diem = 6.5
tuoi = 20

loai_kha = diem >= 6.5 and diem < 8.0
chua_du_18_hoac_tren_60 = tuoi < 18 or tuoi > 60
phu_dinh = not loai_kha

print("Điểm có đạt loại Khá không?", loai_kha)
print("Tuổi chưa đủ 18 hoặc trên 60?", chua_du_18_hoac_tren_60)
print("Phủ định điều kiện loại Khá:", phu_dinh)

# Bài 5.3: Toán tử gán & toán tử đặc biệt

x = 10

x += 5
print("x sau += 5:", x)

x -= 2
print("x sau -= 2:", x)

x *= 3
print("x sau *= 3:", x)

x /= 2
print("x sau /= 2:", x)

x //= 2
print("x sau //= 2:", x)

x **= 2
print("x sau **= 2:", x)

danh_sach = [1, 2, 3, "python"]

print("3 có trong danh_sach không?", 3 in danh_sach)

danh_sach_2 = danh_sach
print("danh_sach và danh_sach_2 có cùng tham chiếu không?",
      danh_sach is danh_sach_2)

# Bài 5.4: Độ ưu tiên toán tử

print(2 + 3 * 4 ** 2)

print((2 + 3) * 4 ** 2)

print(10 > 5 and 3 < 1 or not False)

# Hoạt động 6 - Bài 6.1: Biến & Dynamic Typing

bien = 10
print(bien, type(bien))

bien = "Xin chao"
print(bien, type(bien))

bien = 3.14
print(bien, type(bien))

bien = True
print(bien, type(bien))

# Câu hỏi Bài 6.1:
# Trong Python, biến không bị cố định kiểu dữ liệu khi khai báo.
# Biến có thể được gán cho các đối tượng thuộc kiểu dữ liệu khác nhau.
# Đây là đặc điểm của Dynamic Typing.
#
# Khác với C/C++/Java, biến thường phải khai báo kiểu dữ liệu trước
# và không thể tùy ý gán giá trị thuộc kiểu khác.


# Bài 6.2: Mini bài toán tổng hợp

ho_ten = "Nguyen Van A"
diem_toan = 8.0
diem_ly = 7.5
diem_hoa = 9.0

dtb = (diem_toan + diem_ly + diem_hoa) / 3

la_gioi = dtb >= 8.0
la_kha = dtb >= 6.5 and dtb < 8.0
la_trung_binh = dtb >= 5.0 and dtb < 6.5
la_yeu = dtb < 5.0

print(ho_ten, "- DTB:", round(dtb, 2))
print("Dat loai Gioi?", la_gioi)
print("Dat loai Kha?", la_kha)
print("Dat loai Trung binh?", la_trung_binh)
print("Dat loai Yeu?", la_yeu)
print("Kieu du lieu cua la_gioi:", type(la_gioi))