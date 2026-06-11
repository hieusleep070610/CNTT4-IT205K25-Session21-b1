import logging
logging.basicConfig(
    filename="momo_transactions.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

balance = 0

while True:
    options = input("""========== VÍ MOMO GIẢ LẬP ==========
1. Nạp tiền vào ví
2. Chuyển tiền
3. Xem lịch sử hệ thống
4. Xem số dư tài khoản
5. Thoát chương trình 
===============================================
Chọn chức năng (1-5):""")
    match options:
        case '1':
            try:
                print("--- NẠP TIỀN VÀO VÍ ---")
                deposit = int(input("Nhập số tiền cần nạp: "))
                if deposit <= 0:
                    logging.error(f"InvalidAmountError: Attempted to process -{deposit} VND")
                    print("Lỗi: Số tiền giao dịch phải lớn hơn 0")
                    continue 

                balance = balance + deposit
                logging.info(f"Deposit successful: +{deposit} VND. Current Balance:{balance}")
                print(f"Nạp tiền thành công +{deposit}")
                print(f"Số dư hiện tại:{balance} VND")
            except ValueError:
                logging.error("ValueError: Invalid numeric input for deposit.")
                print("Vui lòng nhập số tiền hợp lệ")
            
        case '2':
            
            number_phone = input("Nhập số điện thoại người gửi:")
            if len(number_phone) != 10 or not number_phone.isdigit():
                print("Số điện thoại phải là định dạng 10 số")
                continue
            transfer_money = int(input("Nhập số tiền chuyển:"))
            if transfer_money >= 10000000:
                logging.warning(f"High value transaction detected: {transfer_money} VND to {number_phone}")

            if transfer_money > balance:
                logging.error(f"InsufficientBalanceError: Attempted to transfer {transfer_money} VND with balance {balance} VND")
                print("Giao dịch thất bại: Số dư của bạn không đủ")
                continue

            if transfer_money <= 0:
                logging.error(f"InvalidAmountError: Attempted to process -{transfer_money} VND")
                print("Số tiền giao dịch phải lớn 0")
                continue

            print(f"Chuyển tiền thành công tới số điện thoại {number_phone}")
            print(f"Số tiền đã chuyển: {transfer_money} VND")
            balance = balance - transfer_money
            logging.info(f"Transfer successful: -{transfer_money} VND to {number_phone}.Current Balance: {balance}")

            print(f"Số dư còn lại:{balance} VND")
        case '3':
            try:
                with open("momo_transactions.log", "r", encoding="utf-8") as file:
                    transaction_logs = file.readlines()
            except FileNotFoundError:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                continue

            if not transaction_logs:
                print("Chưa có lịch sử giao dịch nào trong hệ thống.")
                continue

            print("--- 5 SỰ KIỆN GẦN NHẤT TRONG HỆ THỐNG ---")

            for index, log in enumerate(transaction_logs[-5:], start=1):
                print(f"{index}. {log.strip()}")
        case '4':
            print("--- SỐ DƯ VÍ MOMO ---")
            logging.info(f"Balance checked. Current Balance: {balance}")
            print(f"Số dư hiện tại: {balance}")

        case '5':
            print("Kết thúc chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
