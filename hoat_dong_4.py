import keyword
print(keyword.kwlist)
print("Số lượng từ khóa:", len(keyword.kwlist))

# Câu hỏi 1:
# Thử đặt tên biến trùng với một từ khóa, ví dụ: class = 5.
# Python sẽ báo lỗi SyntaxError vì class là từ khóa dành riêng của Python.
# Từ khóa được Python sử dụng để tạo nên cú pháp của chương trình,
# nên không thể dùng chúng làm tên biến hoặc tên định danh thông thường.
#
# Ví dụ:
# class = 5
#
# Kết quả: SyntaxError: invalid syntax


# Câu hỏi 2:
# Tại sao True, False, None cũng là từ khóa chứ không phải định danh thông thường?
#
# True và False là hai giá trị Boolean đặc biệt của Python,
# dùng để biểu diễn đúng và sai trong các biểu thức logic.
#
# None là giá trị đặc biệt dùng để biểu diễn việc không có giá trị
# hoặc chưa có giá trị.
#
# Vì True, False và None có ý nghĩa đặc biệt trong ngôn ngữ Python
# nên không thể sử dụng chúng làm tên biến thông thường.
#
# Ví dụ:
# True = 10
# False = 20
# None = 30
#
# Các câu lệnh trên đều gây lỗi vì True, False và None là từ khóa đặc biệt của Python, không thể gán giá trị cho chúng.
