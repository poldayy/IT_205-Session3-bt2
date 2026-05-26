#  hệ thống vẫn tiếp tục chạy xuống phần tính thưởng và gửi email dù đã vào nhánh cảnh báo là vì ta thiếu continue để bỏ qua vòng lặp hiện tại nên nó sẽ chạy hết khối lệnh trong vòng lặp

print("─── HỆ THỐNG GỬI EMAIL THƯỞNG TẾT ───")

# Vòng lặp chạy đúng 3 lần cho 3 nhân viên
for employee_number in range(1, 4):
    print("─── Đang xử lý nhân viên số", employee_number, "───")

    # Yêu cầu kế toán nhập dữ liệu
    working_days = int(input("Nhập số ngày công trong tháng: "))

    # Kiểm tra điều kiện
    if working_days == 0:
        print("CẢNH BÁO: Nhân viên nghỉ cả tháng. Không xét duyệt thưởng.")
        continue

    bonus_amount = working_days * 200000
    print("→ Đã gửi Email: Chúc mừng nhận được", bonus_amount, "VNĐ tiền thưởng!")
    print("────────────────────────────────────────\n")

print("Đã hoàn tất quá trình duyệt thưởng cho 3 nhân viên!")