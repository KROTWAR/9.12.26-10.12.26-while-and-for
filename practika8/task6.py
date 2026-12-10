import random
num = random.randint(1, 10)

print('Попробуйте угадать число, которое я загадал за 3 попытки')

for i in range(3):
    attempt = int(input('Введите число: '))
    if num == attempt:
        print('Вы угадали!')
        break
    elif i == 2:
        print(f'Вы не угадали, число было - {num}')
        break
    elif num < attempt:
        print('Неверно, попробуйте число поменьше')
    elif num > attempt:
        print('Неверно, попробуйте число побольше')