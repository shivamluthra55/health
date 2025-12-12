# count = 1
# while count <= 5:
#     print("hello")
#     count += 1

# count = 2
# while count <= 9 :
#     print("shivam")
#     count += 2 

# count = 1
# while count <= 5:
#     print("hello",count)
#     count += 1 

###print numbers from 1 to 5 
# i = 1
# while i <= 5:
#     print(i)
#     i += 1

# print("loop ended")


###print numbers rom 5 to 1
# i = 5
# while i >= 1:
#      print(i)
#      i -= 1
# print("hello ended")

### print numers from 1 to 100
# i = 1
# while i <= 100:
#     print(i)
#     i += 1
# print("loop from 1 to 100 ended")

### print numbers from 100 to 1
# i = 100
# while i>= 1:
#     print(i)
#     i -= 1

### print multiplication table of number n
# n = 3
# while n<=30:
#     print(n)
#     n +=3
### print("multiplication table of n")

# n=int(input("enter number : "))
# i=1
# while i<=10:
#     print(n*i)
#     i +=1

### print thr elements of the following list using this loop:
# (1,4,9,16,25,36,49,64,81,100)

# i = 1
# while i<=50:
#     print("jashan")
#     i +=1


# n = int(input())
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")

# n=int(input())
# for i in range(1,12):
#     print(f"{n}*{12-i}={n*(12-i)}")


# n=int(input())
# for i in range(n):
#     print("shivam")

# n=int(input())
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")
#     print("*" * (2 * i - 1), end="")
#     print()


# n = int(input())
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")      # Fixed: space instead of empty string
#     print("*" * (2 * i - 1), end="")
#     print()


# n = int(input())
# for i in range(1, n + 1):
#     print(" " * (n - i), end="")      # Leading spaces
#     print("*" * (2 * i - 1), end="")  # Stars
#     print("")                           # New line


# n=int(input())
# for i in range(1,n+1):
#     print("*"*n,end="")
#     print("*"*n-i,end="")
#     print("*"*n-2,end="")
#     print("")

# n = int(input())
# for i in range(1, n + 1):
#     if (i==1 or i==n):
#         print("*"* n , end="") 
#     else:        
#         print("*" , end="")
#         print(" "* (n - 2),end="")
#         print("*" , end="")
#         print()


# n = int(input())  # Takes input for the size of the square

# for i in range(1, n + 1):  # Loops from 1 to n (inclusive)
#     if (i == 1 or i == n):  # First or last row
#         print("*" * n, end="")  # Print full row of asterisks
#     else:
#         print("*", end="")  # Left border
#         print(" " * (n - 2), end="")  # Hollow space in the middle
#         print("*", end="")  # Right border
#         print()  # Move to next line        


# n = int(input())  # Takes input for the size of the square

# for i in range(1, n + 1):  # Loops from 1 to n (inclusive)
#     if i == 1 or i == n:  # First or last row
#         print("*" * n)  # Print full row of asterisks and move to next line
#     else:
#         print("*", end="")  # Left border
#         print(" " * (n - 2), end="")  # Hollow space in the middle
#         print("*",end="")
#         print()  # Right border and move to next line

# name=input()
# salary=int(input())
# experience=int(input())
# perform=int(input("excellent,good,or average:"))
# bonus=0
# if experience>10:
#     bonus = 15 +(sal/100)
    
# elif experience>=5 and experience<=10:
#     bonus=10 + (sal/100)
 
# elif experience<5:
#     bonus=5 +(sal/100)
# if perform=="excellent":
#     bonus=5+(bonus/100)   
# print(name)
# print(bonus)
# print(salary+bonus)



# name = input("Enter your name: ")
# salary = int(input("Enter your salary: "))
# experience = int(input("Enter your years of experience: "))
# perform = input("Performance (excellent, good, or average): ")

# bonus = 0

# if experience > 10:
#     bonus = 15 + (salary / 100)
# elif experience >= 5 and experience <= 10:
#     bonus = 10 + (salary / 100)
# elif experience < 5:
#     bonus = 5 + (salary / 100)

# if perform == "excellent":
#     bonus = 5 + (bonus / 100)

# print("Name:", name)
# print("Bonus:", bonus)
# print("Total Salary:", salary + bonus)
    

# name=input("enter your name") 
# salary=int(input())
# credit_score=int(input("enter credit score:"))  
# loan_status=input()
# if salary>=70000:
#     print("eligible")
# elif salary>=50000 and salary < 70000:
#     print("moderate eligible") 
# elif salary<50000:
#     print("not eligible")

# if credit_score>=750:
#     print("strong profile")
# elif credit_score>=650 and credit_score<750:
#     print("average profile")
# elif credit_score<650:
#     print("weak profile")

# print(name)
# print(salary)
# print(credit_score)
# print(loan_status)
    

# n=int(input())
# square=n**2
# last_digit=  
# for i in range(1,1000):
#     if        
# else:
#     print("not automorphic number")


a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))

print("a is greater than b is", a>b)