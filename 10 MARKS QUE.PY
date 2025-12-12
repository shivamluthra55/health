# 🧪 Shivam’s 10-Mark Practice Question
# Q: Write a Python program that takes an integer input n and prints a centered pyramid of stars using nested loops.
# Also define a function print_pyramid(n) to handle the logic.
# def print_pyramid(n):
#     for i in range(1, n + 1):
#         print(" " * (n - i), end="")
#         print("*" * (2 * i - 1))

# # Driver code
# rows = int(input("Enter number of rows: "))
# print_pyramid(rows)







# '''Write a Python program that defines a function print_diamond(n) which prints a centered diamond pattern of stars * based on the input n. The diamond should have 2n - 1 rows:
# - The top half (including the middle row) increases in width
# - The bottom half decreases symmetrically
# 🔧 Constraints:
# - n must be a positive integer ≥ 1
# - Use nested loops and proper spacing
# - Wrap your logic inside a function
# - Use input/output formatting for clarity'''
# def print_diamond(n):
#     # Top half of the diamond
#     for i in range(1, n + 1):
#         print(" " * (n - i) + "*" * (2 * i - 1))
#     # Bottom half of the diamond
#     for i in range(n - 1, 0, -1):
#         print(" " * (n - i) + "*" * (2 * i - 1))
# # Driver code
# rows = int(input("Enter number of rows (n >= 1): "))
# if rows >= 1:
#     print_diamond(rows)


# Write a Python program that defines a function print_hollow_diamond(n) which prints a centered hollow diamond of stars * based on the input n. The diamond should have 2n - 1 rows.
# - Only the border of the diamond should be made of stars
# - Spaces should fill the inside
# - Use nested loops, conditional logic, and proper spacing

# 🔧 Constraints:
# - n must be a positive integer ≥ 2
# - Use input/output formatting
# - Wrap logic inside a function
def print_hollow_diamond(n):
     print(" " * (n - i) + "*" * (2 * i - 1))
    # Bottom half of the diamond
     for i in range(n - 1, 0, -1):
         print(" " * (n - i) + "*" * (2 * i - 1))
 # Driver code
rows = int(input("Enter number of rows (n >= 1): "))
if rows >= 1:
     print_diamond(rows)












