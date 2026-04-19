import math

x = float(input("Введите x: "))
n_terms = int(input("Введите количество членов ряда: "))

s = 0
for n in range(n_terms):
    term = ((-1) ** n) * (x ** (2 * n)) / math.factorial(2 * n)
    s += term

print("cos(x) через ряд =", s)
print("cos(x) через math.cos =", math.cos(x))
print("Разница =", abs(s - math.cos(x)))