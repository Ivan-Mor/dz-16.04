N = int(input("Введите стоимость телефона: "))
k = int(input("Сколько Маша откладывает в день: "))

days = 0
money = 0

while money < N:
    days+=1
    if days % 7 != 0:
        money += k

print(f"Маша накопит за {days} дней")