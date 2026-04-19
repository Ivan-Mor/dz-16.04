import math

x = float(input("Введите x: "))
n_terms = int(input("Введите количество членов ряда: "))

s = 0
for n in range(n_terms):
    term = ((-1) ** n) * (x ** (2 * n + 1)) / math.factorial(2 * n + 1)
    s += term

print("sin(x) через ряд =", s)
print("sin(x) через math.sin =", math.sin(x))
print("Разница =", abs(s - math.sin(x)))