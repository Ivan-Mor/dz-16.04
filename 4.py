numbers = list(map(int, input("Введите числа через пробел: ").split()))

sum_numbers = sum(numbers)
min_number = min(numbers)
max_number = max(numbers)

print("Сумма:", sum_numbers)
print("Минимум:", min_number)
print("Максимум:", max_number)