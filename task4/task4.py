filename = 'Дополнение 4.txt'
with open(filename) as file_object:
    lines = file_object.readlines()

nums = []

for line in lines:
    nums.append(int(line.rstrip()))
    
count = 0
nums.sort()
c = nums[len(nums)//2]
for num in nums:
    if num < c:
        while num < c:
            num += 1
            count += 1
            if count > 20:
                print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
                break
    elif num > c:
        while num > c:
            num -= 1
            count += 1
            if count > 20:
                print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
                break
    if count > 20:
        break

if count <= 20:
    print(count)
