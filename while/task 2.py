stop_list = ['стоп', 'хватит', 'достаточно']
amount = 0
word = ''

while word not in stop_list:
    word = input('Введите слово: ')
    amount += 1
print(f'Кол-во членов последовательности: {amount - 1}')