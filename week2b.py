print("選擇轉換類型：")
print("1: 公里 -> 英里")
print("2: 英里 -> 公里")
print("3: 公斤 -> 磅")
print("4: 磅 -> 公斤")
print("5: 攝氏 -> 華氏")
print("6: 華氏 -> 攝氏")

choice = int(input("請輸入選項 (1-6): "))  #int整數
value = float(input("請輸入數值: "))

if choice == 1:
    result = value * 0.621371
    unit = "英里"
elif choice == 2:                         #eilf 如果沒有選1就怎樣怎樣
    result = value / 0.621371
    unit = "公里"
elif choice == 3:
    result = value * 2.20462
    unit = "磅"
elif choice == 4:
    result = value / 2.20462
    unit = "公斤"
elif choice == 5:
    result = (value * 9/5) + 32
    unit = "°F"
elif choice == 6:
    result = (value - 32) * 5/9
    unit = "°C"                           
else:
    print("輸入錯誤，請重新選擇。")
    exit()

print("結果:", result, unit)
