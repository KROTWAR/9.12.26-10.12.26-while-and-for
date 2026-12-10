amount = int(input('Введите сколько чисел будет: '))
sequence = []

for i in range(amount):
    num = int(input('Введите число: '))
    sequence.append(num)

print(f'Максимальное число - {max(sequence)}')
sequence.remove(max(sequence))
print(f'Второе по величине число - {max(sequence)}')