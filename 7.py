def shifted_binary_search(nums, target):
    low, high = 0, len(nums) - 1
    
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == target:
            return mid
        
        if nums[low] <= nums[mid]:
            if nums[low] <= target < nums[mid]:
                high = mid - 1
            else:
                low = mid + 1
        else:
            if nums[mid] < target <= nums[high]:
                low = mid + 1
            else:
                high = mid - 1
    return -1


try:
    user_input = input("Введите числа через пробел: ")
    nums = list(map(int, user_input.split())) 
    
    target = int(input("Введите число для поиска: "))
    
    
    index = shifted_binary_search(nums, target)
    
    if index != -1:
        print(f"Элемент найден! Индекс: {index}")
    else:
        print("Элемент не найден в списке.")
except ValueError:
    print("Ошибка: пожалуйста, вводите только целые числа.")
