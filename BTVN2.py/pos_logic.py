# Custom Exceptions
class ItemNotFoundError(Exception):
    pass

class InvalidQuantityError(Exception):
    pass

# Data
DRINK_MENU = {
    "P1": {"name": "Phin Sữa Đá", "price": 35000},
    "F1": {"name": "Freeze Trà Xanh", "price": 55000},
    "T1": {"name": "Trà Sen Vàng", "price": 45000}
}

def calculate_total(order_list):
    """Tính tổng tiền từ danh sách giỏ hàng."""
    return sum(item['price'] * item['quantity'] for item in order_list)