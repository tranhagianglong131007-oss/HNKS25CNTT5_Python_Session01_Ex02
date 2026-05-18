print("--- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---")
name_patient = input("Nhập tên bệnh nhân : ")
weight = float(input("Nhập cân nặng bệnh nhân : "))

print("--- KIỂM TRA DỮ LIỆU LƯU TRỮ ---")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

# Trưởng nhóm IT viết thêm dòng này để kiểm tra dữ liệu của cân nặng
print("CẢNH BÁO - Kiểu dữ liệu đang lưu là : ", type(weight))

'''
Hàm input() luôn trả về kiểu chuỗi (str), bất kể bạn nhập số hay chữ

do mặc định input luôn trả về chuỗi nên cần ép kiểu dữ liệu để
lệnh kiểm tra print(type(cân_nặng)) phải trả về <class 'float'>
'''

