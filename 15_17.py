# 🔹 1. Introduction to Lists
fruits = ["apple", "banana", "cherry"]
print("Fruits List:", fruits)

# Lists can hold mixed types
mixed = [1, "hello", 3.14, True]
print("Mixed List:", mixed)

# 🔹 2. Operations on Lists
fruits.append("orange")           # Add item
fruits.insert(1, "grape")         # Insert at index
fruits.remove("banana")           # Remove item
popped = fruits.pop()             # Remove last item
print("After operations:", fruits)
print("Popped item:", popped)

# 🔹 3. Storage Structure
# Lists are dynamic arrays stored in contiguous memory
# Internally, Python resizes the list as needed

# 🔹 4. Re-sizing and Looping
numbers = [10, 20, 30]
numbers += [40, 50]               # Extend list
for num in numbers:
    print("Number:", num)

# 🔹 5. Indexing and Slicing
print("First item:", fruits[0])           # Indexing
print("Last item:", fruits[-1])           # Negative index
print("Slice [1:3]:", fruits[1:3])        # Slicing
print("Full reversed:", fruits[::-1])     # Reverse slice

# 🔹 6. Passing Variables through Functions
def show_value(x):
    print("Value passed:", x)

value = 99
show_value(value)

# 🔹 7. Passing Lists through Functions
def show_list(my_list):
    print("List contents:")
    for item in my_list:
        print("-", item)

my_skills = ["HTML", "CSS", "Python"]
show_list(my_skills)

# Modify list inside function
def add_skill(skill_list, new_skill):
    skill_list.append(new_skill)
    print("Updated skills:", skill_list)

add_skill(my_skills, "JavaScript")
print("Outside function:", my_skills)  # List is modified