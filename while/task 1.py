import random

number = random.randint(1, 100)
num = 0
attempt = 0

while num != number:
    num = int(input('Введите число: '))
    if num > number:
        print(f'Неверно, попробуйте число поменьше')
    elif num < number:
        print(f'Неверно, попробуйте число побольше')
    attempt += 1
else:
    print(f'Вы угадали с {attempt} попытки')