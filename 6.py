arr = [1,2,3,4,5,6,7]
x = int(input("Введите искомое число: "))

left = arr[0]
right = arr[-1]

while left <= right:
    middle = (left + right) // 2

    if arr[middle] == x:
        print(f"Позиция элемента: {middle}")
        break
    elif arr[middle] < x:
        left = middle + 1
    else:
        right = middle - 1
