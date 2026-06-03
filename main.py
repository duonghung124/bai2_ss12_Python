# Dữ liệu ban đầu
saving_accounts = [
    {"account_id": "STK001", "customer_name": "Nguyễn Văn An", "balance": 50000000, "term_months": 6, "interest_rate": 6.5, "status": "active"},
    {"account_id": "STK002", "customer_name": "Trần Thị Bình", "balance": 120000000, "term_months": 12, "interest_rate": 7.2, "status": "active"}
]

def find_account(account_id):
    for acc in saving_accounts:
        if acc["account_id"] == account_id:
            return acc
    return None

def menu():
    print("\n===== HỆ THỐNG QUẢN LÝ TÀI KHOẢN TIẾT KIỆM TECHBANK =====")
    print("1. Xem danh sách sổ tiết kiệm")
    print("2. Mở sổ tiết kiệm mới")
    print("3. Cập nhật thông tin sổ tiết kiệm")
    print("4. Tất toán hoặc xóa sổ tiết kiệm")
    print("5. Tính lãi dự kiến khi đến hạn")
    print("6. Kiểm tra điều kiện rút trước hạn")
    print("7. Thoát chương trình")

while True:
    menu()
    choice = input("Chọn chức năng (1-7): ")

    if choice == "1":
        if not saving_accounts:
            print("Danh sách sổ tiết kiệm hiện đang trống")
        else:
            for i, acc in enumerate(saving_accounts, 1):
                print(f"{i}. Mã sổ: {acc['account_id']} | Khách hàng: {acc['customer_name']} | Số tiền: {acc['balance']} | Kỳ hạn: {acc['term_months']} tháng | Lãi suất: {acc['interest_rate']}%/năm | Trạng thái: {acc['status']}")

    elif choice == "2":
        acc_id = input("Nhập mã sổ tiết kiệm: ").strip().upper()
        if find_account(acc_id):
            print("Mã sổ tiết kiệm đã tồn tại!")
            continue
        name = input("Nhập tên khách hàng: ").strip()
        if not name:
            print("Tên khách hàng không được để trống")
            continue
        try:
            balance = float(input("Nhập số tiền gửi: "))
            term = int(input("Nhập kỳ hạn gửi theo tháng: "))
            rate = float(input("Nhập lãi suất năm: "))
            if balance <= 0 or term <= 0 or rate <= 0:
                raise ValueError
            saving_accounts.append({"account_id": acc_id, "customer_name": name, "balance": balance, "term_months": term, "interest_rate": rate, "status": "active"})
            print("Mở sổ thành công!")
        except ValueError:
            print("Số tiền, kỳ hạn hoặc lãi suất không hợp lệ!")

    elif choice == "4":
        acc_id = input("Nhập mã sổ tiết kiệm cần tất toán: ").strip().upper()
        acc = find_account(acc_id)
        if not acc:
            print("Không tìm thấy mã sổ tiết kiệm!")
        else:
            acc["status"] = "closed"
            print(f"Sổ {acc_id} đã được tất toán.")

    elif choice == "5":
        acc_id = input("Nhập mã sổ tiết kiệm cần tính lãi: ").strip().upper()
        acc = find_account(acc_id)
        if not acc: print("Không tìm thấy mã sổ tiết kiệm!")
        elif acc["status"] == "closed": print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        else:
            interest = acc["balance"] * acc["interest_rate"] / 100 * acc["term_months"] / 12
            print(f"Tiền lãi dự kiến: {interest:,.0f}, Tổng tiền nhận: {acc['balance'] + interest:,.0f}")

    elif choice == "6":
        acc_id = input("Nhập mã sổ tiết kiệm cần kiểm tra: ").strip().upper()
        acc = find_account(acc_id)
        if not acc: print("Không tìm thấy mã sổ tiết kiệm!")
        elif acc["status"] == "closed": print("Không thể thao tác với sổ tiết kiệm đã tất toán")
        else:
            try:
                months = int(input("Nhập số tháng thực gửi: "))
                if months <= 0: raise ValueError
                rate = acc["interest_rate"] if months >= acc["term_months"] else 0.5
                interest = acc["balance"] * rate / 100 * months / 12
                print(f"Lãi suất áp dụng: {rate}%/năm. Tiền lãi thực nhận: {interest:,.0f}, Tổng: {acc['balance'] + interest:,.0f}")
            except ValueError:
                print("Số tháng thực gửi không hợp lệ!")

    elif choice == "7":
        print("Đã thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")