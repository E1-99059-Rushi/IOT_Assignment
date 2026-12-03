lst = []

n = int(input("Enter number of elements: "))

for i in range(n):
    num = int(input("Enter number: "))
    lst.append(num)

largest = lst[0]

for i in lst:
    if i > largest:
        largest = i

print("Largest number is:", largest)