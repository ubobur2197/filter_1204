# 1
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

filtered_nums = list(filter(lambda num: num % 3 == 0 and num > 5, numbers))

print(filtered_nums)


# 2
words = ['radar', 'oppo', 'apple']

palindrom_words = list(filter(lambda word: word == word[::-1], words))

print(palindrom_words)


# 3
lst = [10, 20, 30, 40, 50, 60]

result = list(filter(lambda x: x[0] % 2 == 1, enumerate(lst)))

result = [x[1] for x in result]

print(result)


# 4
words = ['Bobur', 'olma', 'Uzbekistan', 'meva']

result = list(filter(lambda word: word[0].isupper(), words))

print(result)


# 5
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, -1, 0]

filtered_numbers = list(filter(lambda num: num % 2 != 0 and num > 0, numbers))

print(filtered_numbers)
