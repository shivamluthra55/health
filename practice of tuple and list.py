# # Write a program to store seven marks in a list entered by the user.
# fruits =[]
# f1=input("enter fruits :")
# fruits.append(f1)
# f2=input("enter fruits :")
# fruits.append(f2)
# f3=input("enter fruits :"))
# fruits.append(f3)
# f4=input("enter fruits :"))
# fruits.append(f4)
# f5=input("enter fruits :"))
# fruits.append(f5)
# f6=input("enter fruits :"))
# fruits.append(f6)
# f7=input("enter fruits :"))
# fruits.append(f7)
# print(fruits)
#Write a program to accept marks of 6 students and display them in a sorted manner
# marks =[]
# f1=int(input("enter marks :"))
# marks.append(f1)
# f2=int(input("enter marks :"))
# marks.append(f2)
# f3=int(input("enter marks :"))
# marks.append(f3)
# f4=int(input("enter marks :"))
# marks.append(f4)
# f5=int(input("enter marks :"))
# marks.append(f5)
# f6=int(input("enter marks :"))
# marks.append(f6)

# marks.sort()
# print(marks)
#Check that a tuple type cannot be changed in python.
# a= (2,3,"shivam")
# a[2] = "garry" 


# 📝 20 Python List Questions

# 🔹 Part A: 10 Simple Problems

# Q1. Maximum Sum Pair (Rajan & Gagan Game)
# Rajan and Gagan are playing a game. The game says, they have been given a list of numbers and they have to find out a pair in the list having maximum sum. Gagan is confused and is not able to find the required pair, help him to find the solution.
# Input Format
# First line: Integer N (size of list)
# Second line: N integers (list elements)
# Output Format
# Print the pair of numbers having maximum sum separated by space
# Constraints
# 2 ≤ N ≤ 1000
# Sample Test Case
# Input
# 6
# 5 1 9 3 7 8
# Output
# 9 8

# Q2. Sum of List Elements
# You are given a list of numbers. Your task is to calculate the sum of all elements.
# Input Format
# First line: N
# Second line: N integers
# Output Format
# Print sum of elements
# Sample Test Case
# Input
# 5
# 1 2 3 4 5
# Output
# 15

# Q3. Find Maximum and Minimum
# Find the largest and smallest element in a list.
# Input Format
# N
# N integers
# Output Format
# Print max and min separated by space
# Sample Test Case
# Input
# 5
# 10 4 8 20 2
# Output
# 20 2

# Q4. Reverse a List
# Reverse the given list.
# Input
# 5
# 1 2 3 4 5
# Output
# 5 4 3 2 1

# Q5. Count Occurrence of an Element
# Count how many times a given element appears.
# Input
# 7
# 1 2 3 2 4 2 5
# 2
# Output
# 3

# Q6. Remove Duplicates
# Remove duplicate elements and print unique elements.
# Input
# 7
# 1 2 2 3 4 4 5
# Output
# 1 2 3 4 5

# Q7. Square of Each Element
# Print square of each element.
# Input
# 5
# 1 2 3 4 5
# Output
# 1 4 9 16 25

# Q8. Even and Odd Numbers
# Separate even and odd numbers.
# Input
# 6
# 1 2 3 4 5 6
# Output
# Even: 2 4 6  
# Odd: 1 3 5

# Q9. Second Largest Element
# Find the second largest element in the list.
# Input
# 5
# 10 20 4 45 99
# Output
# 45

# Q10. Palindrome List
# Check if a list is palindrome.
# Input
# 5
# 1 2 3 2 1
# Output
# Palindrome

# 🔹 Part B: 10 Complex (Real-world) Problems

# Q11. Student Pass/Fail Result
# A teacher has two lists: student names and marks. Print whether each student has passed (≥40) or failed.
# Input
# 4
# Alice Bob Charlie David
# 85 32 67 28
# Output
# Alice Pass  
# Bob Fail  
# Charlie Pass  
# David Fail

# Q12. Student Phone Directory
# Maintain two lists: names and phone numbers. Print the phone number when a student’s name is searched.
# Input
# 4
# Alice Bob Charlie David
# 9876543210 9123456789 9988776655 9112233445
# Charlie
# Output
# 9988776655

# Q13. Shop Billing System
# A shop has items, prices, and quantities purchased. Print the total bill.
# Input
# 3
# Pen Book Eraser
# 10 50 5
# 2 3 4
# Output
# 185

# Q14. Cryptography (Caesar Cipher)
# Encrypt the English alphabet by shifting letters by 3 positions.
# Input
# abcxyz
# Output
# defabc

# Q15. Merge Subject Marks
# Two lists store marks of students in two subjects. Print total marks.
# Input
# 4
# 40 55 65 70
# 45 35 60 80
# Output
# 85 90 125 150

# Q16. Common Students in Two Classes
# Print the students present in both classes.
# Input
# 5
# Amit Rajan Neha Gagan Priya
# 4
# Rajan Anil Priya Sneha
# Output
# Rajan Priya

# Q17. Attendance Tracker
# Two lists: student names and attendance ("P" or "A"). Print each student’s status.
# Input
# 3
# Riya Meena Sohan
# P A P
# Output
# Riya Present  
# Meena Absent  
# Sohan Present

# Q18. Shopping Cart Discount
# Items, prices, and discount percentages are given. Print final prices.
# Input
# 3
# Shirt Pant Shoes
# 1000 1500 2000
# 10 20 5
# Output
# Shirt 900  
# Pant 1200  
# Shoes 1900

# Q19. Hospital Patient Fever Check
# Patients’ names and temperatures are given. Print names of patients with fever (≥100°F).
# Input
# 4
# Amit Sita Raju Neha
# 98 101 99 102
# Output
# Sita  
# Neha

# Q20. Banking Transactions
# Accounts, balances, and withdrawal amounts are given. Print updated balances.
# Input
# 3
# 101 102 103
# 5000 3000 2000
# 1000 500 1500
# Output
# 101 4000  
# 102 2500  
# 103 500


# Q1. Maximum Sum Pair
N = int(input())
lst = list(map(int, input().split()))
lst.sort()
print(lst[-1], lst[-2])

# Q2. Sum of List Elements
N = int(input())
lst = list(map(int, input().split()))
print(sum(lst))

# Q3. Find Maximum and Minimum
N = int(input())
lst = list(map(int, input().split()))
print(max(lst), min(lst))

# Q4. Reverse a List
N = int(input())
lst = list(map(int, input().split()))
print(*lst[::-1])

# Q5. Count Occurrence of an Element
N = int(input())
lst = list(map(int, input().split()))
x = int(input())
print(lst.count(x))

# Q6. Remove Duplicates
N = int(input())
lst = list(map(int, input().split()))
print(*sorted(set(lst), key=lst.index))

# Q7. Square of Each Element
N = int(input())
lst = list(map(int, input().split()))
print(*[x**2 for x in lst])

# Q8. Even and Odd Numbers
N = int(input())
lst = list(map(int, input().split()))
even = [x for x in lst if x % 2 == 0]
odd = [x for x in lst if x % 2 != 0]
print("Even:", *even)
print("Odd:", *odd)

# Q9. Second Largest Element
N = int(input())
lst = list(map(int, input().split()))
print(sorted(set(lst))[-2])

# Q10. Palindrome List
N = int(input())
lst = list(map(int, input().split()))
print("Palindrome" if lst == lst[::-1] else "Not Palindrome")



# Q11. Student Pass/Fail Result
N = int(input())
names = input().split()
marks = list(map(int, input().split()))
for i in range(N):
    print(f"{names[i]} {'Pass' if marks[i] >= 40 else 'Fail'}")

# Q12. Student Phone Directory
N = int(input())
names = input().split()
phones = input().split()
search = input()
print(phones[names.index(search)])

# Q13. Shop Billing System
N = int(input())
items = input().split()
prices = list(map(int, input().split()))
qty = list(map(int, input().split()))
total = sum(prices[i] * qty[i] for i in range(N))
print(total)

# Q14. Cryptography (Caesar Cipher)
text = input()
encrypted = ''.join([chr((ord(c) - 97 + 3) % 26 + 97) for c in text])
print(encrypted)

# Q15. Merge Subject Marks
N = int(input())
sub1 = list(map(int, input().split()))
sub2 = list(map(int, input().split()))
print(*[sub1[i] + sub2[i] for i in range(N)])

# Q16. Common Students in Two Classes
N1 = int(input())
class1 = input().split()
N2 = int(input())
class2 = input().split()
common = set(class1) & set(class2)
print(*common)

# Q17. Attendance Tracker
N = int(input())
names = input().split()
status = input().split()
for i in range(N):
    print(f"{names[i]} {'Present' if status[i] == 'P' else 'Absent'}")

# Q18. Shopping Cart Discount
N = int(input())
items = input().split()
prices = list(map(int, input().split()))
discounts = list(map(int, input().split()))
for i in range(N):
    final_price = prices[i] - (prices[i] * discounts[i] // 100)
    print(f"{items[i]} {final_price}")

# Q19. Hospital Patient Fever Check
N = int(input())
names = input().split()
temps = list(map(int, input().split()))
for i in range(N):
    if temps[i] >= 100:
        print(names[i])

# Q20. Banking Transactions
N = int(input())
accounts = input().split()
balances = list(map(int, input().split()))
withdrawals = list(map(int, input().split()))
for i in range(N):
    print(f"{accounts[i]} {balances[i] - withdrawals[i]}")






        
    

      







