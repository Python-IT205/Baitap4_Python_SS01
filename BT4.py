import random
print("---KẾT QUẢ CHUẨN HOÁ DỮ LIỆU---")
temperature = float(input("Nhập nhiệt độ cơ thể: "))
heart_rate = int(input("Nhập nhịp tim: "))
maBn = random.randint(100,999)
temperature_check = type(temperature)
heart_rate_check = type(heart_rate)
print(f"Mã bệnh nhân: BN{maBn}")
print(f"Nhiệt độ cơ thể: {temperature} độ C")
print(f"Kiểm tra kiểu dữ liệu: {temperature_check}")
print(f"Nhịp tim: {heart_rate}")
print(f"Kiểm tra kiểu dữ liệu nhịp tim: {heart_rate_check}")

#Phân tích: 