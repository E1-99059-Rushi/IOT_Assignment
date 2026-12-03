def overlapping(list1, list2):

    for i in list1:
        if i in list2:
            return True

    return False


a = [1, 2, 3, 4]
b = [5, 6, 3, 7]

print(overlapping(a, b))