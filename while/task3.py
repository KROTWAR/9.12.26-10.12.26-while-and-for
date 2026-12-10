sequence_nums = []

while True:
    num_for_sequence = int(input('Введите число для последовательности, которое делится на 7: '))

    if num_for_sequence % 7 != 0:
        print(f'Количество чисел в последовательности = {len(sequence_nums)}')
        break
    else:
        sequence_nums.append(num_for_sequence)