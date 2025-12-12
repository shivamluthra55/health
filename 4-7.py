# 🔹 1. If-Else Statement
age = int(input("Enter your age: "))
if age >= 18:
    print("You're an adult.")
else:
    print("You're a minor.")

# 🔹 2. Nested If-Else
score = int(input("Enter your test score: "))
if score >= 90:
    print("Grade: A")
    if score > 95:
        print("Excellent performance!")
elif score >= 75:
    print("Grade: B")
else:
    print("Grade: C or below")

# 🔹 3. If-Elif-Else
day = input("Enter a day: ").lower()
if day == "monday":
    print("Start of the week!")
elif day == "friday":
    print("Almost weekend!")
elif day == "sunday":
    print("Rest day!")
else:
    print("Just another day.")

# 🔹 4. Match Statement (Python 3.10+)
# Similar to switch-case in other languages
fruit = input("Enter a fruit: ").lower()
match fruit:
    case "apple":
        print("Apples are red or green.")
    case "banana":
        print("Bananas are yellow.")
    case "orange":
        print("Oranges are orange!")
    case _:
        print("Unknown fruit.")

# 🔁 5. While Loop
count = 1
while count <= 5:
    print("Count is:", count)
    count += 1

# 🔁 6. For Loop
colors = ["red", "green", "blue"]
for color in colors:
    print("Color:", color)

# 🔁 7. For Loop with Range
for i in range(1, 6):
    print("Number:", i)

# 🔁 8. Loop with Break and Continue
for i in range(1, 10):
    if i == 5:
        print("Skipping 5")
        continue
    if i == 8:
        print("Breaking at 8")
        break
    print("i =", i)