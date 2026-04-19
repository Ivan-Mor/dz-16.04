n = int(input("Введите кол-во чисел Фибоначчи которые вы хотите вывести: "))

a = 1
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c

