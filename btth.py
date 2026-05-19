""" 
Nhập số lượng nhân viên
nhập thông tin sinh viên
- Họ tên
- Số ngày đi làm
+ kiểm tra: 
trên 20: tốt
dưới 20: kém
 """

while True:
    while True:
        employee_count = int(input("Nhập số lượng nhân viên: "))
        if employee_count > 0:
            break
        print("Số lượng nhân viên phải là số dương. Vui lòng nhập lại.")

    for i in range(1, employee_count + 1):
        print(f"\nNhập thông tin nhân viên thứ {i}:")
        name = input("Họ tên: ")
        days_worked = int(input("Số ngày đi làm: "))

        if days_worked > 20:
            print("Xếp loại: Tốt")
        else:
            print("Xếp loại: Kém")

        print(f'Thông tin nhân viên: Họ tên: {name}, Số ngày đi làm: {days_worked}')

    choice = input("\nBạn muốn tiếp tục không? (y/n): ").lower()
    if choice != 'y':
        print("Thoát chương trình.")
        break
