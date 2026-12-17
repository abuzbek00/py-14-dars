import random
jon = 0

while jon < 10:
    son_1 = random.randint(1,100)
    son_2 = random.randint(1,100)
    print(f"Ball = {jon}")
    javob = int(input(f"{son_1} + {son_2} = "))

    if son_1 + son_2 == javob:
        jon = jon + 1
        print("+1")
    else:
        jon = jon - 1
        print("-1")

print("Yuttingiz")