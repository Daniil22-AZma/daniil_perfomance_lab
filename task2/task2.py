filename1 = 'file1.txt'
filename2 = "file2.txt"
with open(filename1) as file1:
    x1, y1 = map(float, file1.readline().strip().split())
    a, b = map(float, file1.readline().strip().split())

xy = []
with open(filename2) as file2:
    for i in file2:
        x, y = map(float, i.strip().split())
        xy.append((x, y))

for i in xy:
    res = (i[0] - x1)**2 / a**2 + (i[1] - y1)**2 / b**2
    if abs(res-1) <= 1e-10:
        print("0")
    elif abs(res) < 1:
        print("1")
    else:
        print("2")
