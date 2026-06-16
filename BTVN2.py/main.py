import logging
from pos_logic import DRINK_MENU, calculate_total, ItemNotFoundError, InvalidQuantityError

# Cấu hình logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

current_order = []

def display_menu():
    print("\n--- THỰC ĐƠN HIGHLANDS COFFEE ---")
    for code, info in DRINK_MENU.items():
        print(f"[{code}] - {info['name']} - {info['price']:,} VNĐ")

def add_to_order():
    code = input("Nhập mã đồ uống: ").upper().strip()
    try:
        if code not in DRINK_MENU:
            raise ItemNotFoundError(f"Code: {code}")
        
        qty_input = input("Nhập số lượng: ")
        try:
            qty = int(qty_input)
        except ValueError:
            logging.error("ValueError - Invalid quantity input")
            print("Vui lòng nhập số lượng là một số nguyên!")
            return

        if qty <= 0:
            raise InvalidQuantityError(f"Quantity: {qty}")
        
        # Thêm vào giỏ
        current_order.append({
            "code": code, 
            "name": DRINK_MENU[code]['name'], 
            "price": DRINK_MENU[code]['price'], 
            "quantity": qty
        })
        logging.info(f"Added {qty} of {code} to order.")
        print(f"Đã thêm {qty} x {DRINK_MENU[code]['name']} vào giỏ hàng.")
        
    except ItemNotFoundError as e:
        logging.warning(f"ItemNotFoundError - {e}")
        print("Mã đồ uống không hợp lệ, vui lòng kiểm tra lại thực đơn!")
    except InvalidQuantityError as e:
        logging.warning(f"InvalidQuantityError - {e}")
        print("Số lượng phải lớn hơn 0!")

# ... (Bạn tiếp tục triển khai các hàm view_order, checkout tương tự)