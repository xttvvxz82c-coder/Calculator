a = float(input("ведите первое число: "))
b = float(input("ведите второе число: "))
f = str(input("Введите операцию: "))
if f == "+":
    print(f"Результат: {a + b}")
elif f == "-":
    print(f"Результат: {a - b}")
elif f == "*":
    print(f"Результат: {a * b}")
elif f == "/":
    if b == 0:
        print("Ошибка деления на ноль")
    else:
        print(f"Результат: {a / b}")
