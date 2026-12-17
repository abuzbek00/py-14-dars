yigindi = 0

while True:
    son = int(input("Sonni kiriting (to'xtatish uchun 0): "))
    if son == 0:
        break 
    yigindi += son

print(f"Yig'indi: {yigindi}")