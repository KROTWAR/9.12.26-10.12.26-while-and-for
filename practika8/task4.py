population = int(input('Введитe стартовое количество организмов: '))
increase = int(input('Введите среднесуточное увеличение в процентах: '))
days = int(input('Введите количество дней для размножения: '))

for i in range(1, days + 1):
    print(f'На {i} день популяция равна {population:.2f}')
    population += population * (increase / 100)