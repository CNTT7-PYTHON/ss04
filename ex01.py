# 1 Cho phép thu ngân nhập vào tổng số tiền ban đầu của hóa đơn (số nguyên).
total_money = int(input("Nhập vào số tiền ban đầu: "));
# Áp dụng các kiến thức đã học để tính số tiền giảm giá:
# Nếu hóa đơn từ 500,000 VND trở lên: Giảm 10% trên tổng số tiền.
if (total_money >= 500000):  #500.000 -> 10% -> 50.000
    # total_money = total_money - 50000 
    dis_money = (total_money * 0.1) # Số tiền cần giảm
    total_money = total_money - dis_money # Số tiền đã giảm
    # total_money = total_money * 0.9
# Nếu hóa đơn dưới 500,000 VND: Không được giảm giá (Giảm 0%).
print("Số tiền cần phải giảm",dis_money)
print("Tổng số tiền phải trả", total_money);