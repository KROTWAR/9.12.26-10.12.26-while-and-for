num = int(input('Введите число: '))
total = 0

for i in range(1, num + 1):
    if i % 2 == 0:
        total -= i
    elif i % 2 == 1:
        total += i

print(f'Знакопеременная сумма {num} = {total}')