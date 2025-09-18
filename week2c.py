print("選擇轉換類型：")
print("1: 長度（公里 ↔ 英里）")
print("2: 重量（公斤 ↔ 磅）")
print("3: 溫度（攝氏 ↔ 華氏）")

choice = int(input("請輸入選項 (1-3): "))
value = float(input("請輸入數值: "))

if choice == 1:  # 長度
    km_to_mile = value * 0.621371
    mile_to_km = value / 0.621371
    print(value, "公里 =", km_to_mile, "英里")
    print(value, "英里 =", mile_to_km, "公里")

elif choice == 2:  # 重量
    kg_to_lb = value * 2.20462
    lb_to_kg = value / 2.20462
    print(value, "公斤 =", kg_to_lb, "磅")
    print(value, "磅 =", lb_to_kg, "公斤")

elif choice == 3:  # 溫度
    c_to_f = (value * 9/5) + 32
    f_to_c = (value - 32) * 5/9
    print(value, "°C =", c_to_f, "°F")
    print(value, "°F =", f_to_c, "°C")

else:
    print("輸入錯誤，請重新選擇。")
