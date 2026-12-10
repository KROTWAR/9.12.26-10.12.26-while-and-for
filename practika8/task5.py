amount = int(input('Введите сколько чисел будет: '))
max1 = 0
max2 = 0

for i in range(amount):
    num = int(input('Введите число: '))
    if num > max1:
        max2 = max1
        max1 = num
    elif num > max2:
        max2 = num

print(f'Максимальное число - {max1}')
print(f'Второе по величине число - {max2}')