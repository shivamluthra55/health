def is_even(num):
    return num % 2 == 0
numbers = [1, 2, 3, 4, 5, 6]
even_numbers = list(filter(is_even, numbers))
print(even_numbers)  # Output: [2, 4, 6]


numbers = [10, 15, 20, 25, 30]
filtered = list(filter(lambda x: x > 20, numbers))
print(filtered)  # Output: [25, 30]


names = ["Raj", "Simran", "Aman", "Priya"]
short_names = list(filter(lambda name: len(name) <= 4, names))
print(short_names)  # Output: ['Raj', 'Aman']


texts = ["hello", "", "world", "", "python"]
non_empty = list(filter(None, texts))
print(non_empty)  # Output: ['hello', 'world', 'python']



from functools import reduce

numbers = [1, 2, 3, 4, 5, 6]

# Using reduce to filter even numbers
even_numbers = reduce(
    lambda acc, x: acc + [x] if x % 2 == 0 else acc,
    numbers,
    []
)

print(even_numbers)  # Output: [2, 4, 6]



numbers = [1, 2, 3, 4, 5, 6]

# Filter even numbers
filtered = filter(lambda x: x % 2 == 0, numbers)
# Double each filtered number
mapped = map(lambda x: x * 2, filtered)

print(list(mapped))  # Output: [4, 8, 12]
l1=[1,2,3,4,5]
l2=[6,7,8,9,10]
l1.append(l2)
print(l1)

