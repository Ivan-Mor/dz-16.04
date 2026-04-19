numbers = list(map(int, input("Введите числа через пробел: ").split()))

duplicates = {}

for num in numbers:
    count = numbers.count(num)
    if count > 1:
        duplicates[num] = count

if len(duplicates) == 0:
    print("Все элементы уникальны")
else:
    print("Не все элементы уникальны")
    print("Повторяющиеся элементы:")

    for num, count in duplicates.items():
        print(num, "-", count, "раз(а)")