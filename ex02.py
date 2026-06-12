total = 0; number_day = 8; count=0
for i in range(1, number_day):
    day_work = int(input(f"Nhập doanh thu ngày {i}: "))
    total = total + day_work
    if(day_work>=5000000):
        count += 1
print("Tổng doanh thu tuần:", total)
print("Doanh thu trung bình:", total / number_day)
print("số ngày có doanh thu lớn hơn 5000,000:",count)