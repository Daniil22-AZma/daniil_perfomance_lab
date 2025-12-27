def f(n, m):
    a = [i for i in range(1, n+1)]
    a1 = []
    index = 0
    while True:
        el = a[index]
        if el in a1:
            break
        a1.append(el)
        index1 = (index + m) % len(a) - 1
        index = index1
    for i in a1:
        print(i, end = '')



n1, m1, n2, m2 = map(int, input('Введите аргументы: ').split())
f(n1, m1)
f(n2, m2)
