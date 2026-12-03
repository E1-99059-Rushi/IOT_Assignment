def filter_long_words(words, length):

    result = []

    for word in words:
        if len(word) > length:
            result.append(word)

    return result


words = ["apple", "banana", "cat", "elephant", "dog"]

n = int(input("Enter minimum length: "))

print(filter_long_words(words, n))