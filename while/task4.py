sequence_nums = []

while True:
    user_input = input('Введите оценку от 1 до 5 (или 0 для завершения): ')

    if not user_input.isdigit():
        print('Ошибка: нужно ввести целое число.')
        continue

    num = int(user_input)

    if num == 0:
        print(f'Количество пятерок в последовательности = {sequence_nums.count(5)}')
        break
    elif 1 <= num <= 5:
        sequence_nums.append(num)
    else:
        print('Оценка должна быть от 1 до 5. Попробуйте ещё раз.')