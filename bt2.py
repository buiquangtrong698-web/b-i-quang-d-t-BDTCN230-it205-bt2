express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
current_order = []

# Thêm "GE104" vào cuối danh sách.
express_orders.append("GE104")
# Chèn "GE100-FAST" vào đầu danh sách vì đây là đơn hỏa tốc.
express_orders.insert(0,"GE100-FAST")
# Sửa "GE102-WRONG" thành "GE102-UPDATED"
express_orders[2] = "GE102-UPDATED"
# Xóa "GE103-CANCEL" vì khách đã hủy đơn.
express_orders.remove("GE103-CANCEL")
# Lấy đơn hàng đầu tiên ra khỏi danh sách bằng pop(0) và lưu vào biến current_order.
current_order = express_orders.pop(0)

print(f"danh sách đơn hàng còn lại : {express_orders}")
print(f"đơn hàng đang giao : {current_order}")
