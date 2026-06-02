#Ở dòng gọi hàm đang gán tham số sai khi gán 15000 vào phần discount('giảm giá') và 0.1 vào phần shipping_fee(phí ship) nên là sẽ gây ra số âm khi tính ra số tiền khách hàng cần thanh toán
#việc gán sai tham số ở câu 1 khiến cho việc là số tiền đơn giá trừ đi một số lớn hơn khi lấy đơn giá nhân với mã giảm giá mà ở đây là 15000 nên khi trừ đi sẽ ra số âm khiến cho phép tính bị sai
# DÒNG FINAL_PAYment gây ra lỗi type error vì đang là string không phải là các số nguyên hoặc số thực nên gây ra lỗi
# biến order_total đang mang giá trị none vì trên hàm chưa có phần return dể trả về giá trị
# sự khác biệt giữa print và return:print là sẽ chỉ in ra kết quả còn return là sẽ trả về một giá trị
# cần sửa hàm calculate là thêm dòng return để nó trả về giá trị 
# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = float(price - (price * discount) + shipping_fee)
    print("Đã tính xong tổng tiền:", total)
    # Hàm đang kết thúc tại đây
    return total
# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)
# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000
print("Khách hàng cần thanh toán:", final_payment)