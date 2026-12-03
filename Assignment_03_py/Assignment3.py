lst = []

n = int(input("Enter number of elements: "))

for i in range(n):
    value = input("Enter element: ")
    lst.append(value)

print("Original List:", lst)

print("Alternate Elements:")

for i in range(0, n, 2):
    print(lst[i])