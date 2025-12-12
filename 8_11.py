# 🔹 Break: Exit loop early
for i in range(1, 10):
    if i == 5:
        print("Breaking at", i)
        break
    print("i =", i)

# 🔹 Continue: Skip current iteration
for i in range(1, 6):
    if i == 3:
        print("Skipping", i)
        continue
    print("i =", i)

# 🔹 Pass: Placeholder (does nothing)
for i in range(1, 4):
    if i == 2:
        pass  # You can add logic later
    print("i =", i)



#right angled triangle
rows = 5
for i in range(1, rows + 1):
    print("*" * i) 

#inverted triangle
for i in range(5, 0, -1):
    print("*" * i)  


#pyramid pattern
rows = 5
for i in range(1, rows + 1):
    print(" " * (rows - i) + "*" * (2 * i - 1))  


#number grid
for i in range(1, 4):
    for j in range(1, 4):
        print(j, end=" ")
    print()


