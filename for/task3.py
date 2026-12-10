m = int(input('введите первое число '))
n = int(input('второе число '))

if n < m:
    for i in range(m, n, -1):
        print(i)


for i in range(m, n+1):
    print(i)