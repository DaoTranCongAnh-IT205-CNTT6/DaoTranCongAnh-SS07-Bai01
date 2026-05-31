# Vì các phương thức như strip(), title(), upper(), lower() không thay đổi trực tiếp chuỗi gốc vì trong Python, 
# chuỗi (string) là kiểu dữ liệu bất biến (immutable),
# thế nên khi print(student_name) thì nó sẽ in ra chuỗi gốc chứ ko phải chuỗi cũ
# Cách giải quyết: print trực tiếp tới những chuỗi mới

student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

'''student_name.strip()
student_name.title()

student_code.strip()
student_code.upper()

email.strip()
email.lower()'''

print("Họ tên:", student_name.strip().title())
print("Mã học viên:", student_code.strip().title())
print("Email:", email.strip().lower())