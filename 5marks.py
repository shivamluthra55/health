# - Write a Python program to check whether a number is divisible by both 3 and 5 using if-else.
# If it is divisible by both, print "Divisible by both", else print "Not divisible by both".
# - Create a Python program using if-elif-else to classify a person's age group.
# Input: age (integer)
# Output:
# - "Child" if age < 13
# - "Teen" if age is between 13 and 19
# - "Adult" if age is between 20 and 59
# - "Senior" if age ≥ 60
# - Write a Python program using a match statement to print the day of the week based on user input (1 to 7).
# Example: Input 3 → Output "Wednesday"
# - Write a Python program using a while loop to print the first 5 even numbers starting from 2.
# - Write a Python program using a for loop to calculate the factorial of a given number.
# Example: Input 5 → Output 120


# n=int(input())
# if(n % 3==0 and n % 5==0):
#     print("Divisible by both")
# else:
#     print("Not divisible by both")

# age=int(input())
# if age < 13:
#     print("Child")
# elif age>=13 and age <19:
#     print("Teen")
# elif age >=20 and age <=59:
#     print("Adult")
# else:
#     print("Senior")   


# n = int(input())


# if n==1:
#         print("Monday")
# elif n==2:
#         print("Tuesday")
# elif n==3:
#         print("Wednesday")  
# elif n==4:
#         print("Thursday")      
# elif n==5:
#         print("Friday")
# elif n==6:
#         print("Saturday") 
# elif n==7:
#         print("sunday")
# else:
#         print("not valid number") 



# n=int(input())
# while(n>11):
#     if(n%2==0):
#         print(n)
#         n+=2


# count = 0
# n = 2

# while count < 5:
#     print(n)
#     n += 2
#     count += 1


# n=int(input())
# product=1
# for i in range(1,n+1):
#     product=product * i
# print(product)    



#  5-Mark Style Questions (Short Coding)
# - Loop with Range
# Write a program using a for loop and range() to print all even numbers between 1 and 20.
# - Break Statement
# Write a program that keeps printing numbers from 1 to 10, but stops when the number is 6.
# - Continue Statement
# Write a program that prints numbers from 1 to 10, but skips printing multiples of 3.
# - Pass Statement
# Write a program with a loop from 1 to 5. If the number is 3, use pass. Show that the loop still continues normally.
# - Nested Loop (Simple)
# Write a program using nested loops to print a multiplication table for numbers 1 to 5.

# n=int(input())
# for i in range(1,n+1):
#     if(i%2==0):
#         print(i)

# n=int(input())
# for i in range(1,n+1):
#     if(i==6):
#         break
#     print(i)   

# for i in range(1,11):
#     if(i%3==0):
#         continue
#     print(i) 

# for i in range(1,6):
#     if(i==3):
#         pass
#     print(i) 


# 🔹 5-Mark Style Questions (Short Coding / Conceptual)
# - Defining & Calling Functions
# Write a function greet() that prints "Hello, Shivam!". Call it 3 times.
# - Required Arguments
# Define a function add(a, b) that returns the sum of two numbers. Call it with two arguments and print the result.
# - Keyword Arguments
# Write a function student(name, age) and call it using keyword arguments in different order.
# - Default Arguments
# Define a function power(base, exp=2) that returns base raised to exp. Show calls with one and two arguments.
# - Variable-Length Arguments
# Write a function total(*numbers) that returns the sum of all numbers passed to it. Test it with 3 and 5 arguments.
# - Scope (Local vs Global)   

# def greet():
#     print("hello")
# greet() 
# greet() 
# greet()  

# def add():
#     a=int(input())
#     b=int(input())
#     print(a+b)
#     return (a+b)
# c=add()    

# def add(a, b):          # required arguments
#     return a + b

# # calling with two arguments
# c = add(5, 7)
# print("The sum is:", c)

# def student(name,age):
#     print("name:",name)
#     print("age:",age)
    
   
# a=student(name="shivam",age=18)
# b=student(name="shivam",age=18)


# Function with a default argument
# def power(base, exp=2):
#     return base ** exp

# # Calling with one argument (uses default exp=2)
# print("Square of 5:", power(5))

# # Calling with two arguments
# print("2 raised to 3:", power(2, 3))


# def total(*numbers):
#     return sum(numbers)
# print(total(1,2,3))
# print(total(1,2,3,4,5))



# - Scope (Local vs Global)
# Write a program where a variable x = 10 is defined globally, and inside a function you define another x = 20. Print both values to show scope difference.
# - Global Statement
# Write a program where you modify a global variable inside a function using the global keyword.
# - Call by Value vs Call by Reference
# Write a function that tries to modify an integer and a list passed to it. Show how the integer remains unchanged but the list changes.
# - Recursive Function
# Write a recursive function to calculate factorial of a number.
# - Lambda Function
# Write a lambda function to find the square of a number. Call it for numbers 2, 3, and 5.

# n=int(input())
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")

# n=int(input())
# product=1
# for i in range(1,n+1):
#     product=product*i
#     print(product)

# n=int(input())
# total=0  
# for i in range(1,n+1):
#     total+=i
#     print(total)

   
# def factorial(n):
#     if(n==0 or n==1):
#         return 1
#     return n * factorial(n-1)
# n=int(input())
# print(f"the factorial is:{factorial(n)}")


# def greatest(a,b,c):
   
#     if (a>=b and a>=c):
#         return a
#     elif (b>=a and b>=c):
#         return b
#     else:
#         return c
# a=2
# b=3
# c=1  
# print(greatest(a,b,c))


# def f_to_c():
#     return 5*(f-32)/9
# f=int(input())
# print(round(f_to_c(),3))

# print("a")
# print("b",end="")
# print("c",)





# def sum(n):
#     if(n==1):
#        return 1
#     return n + sum(n-1)
# print(sum(3))


# def pattern(m):
#     if(m==0):
#         return
#     print("*" * m)
#     pattern(m-1)
# pattern(5) 


# square=lambda x:x**2
# print(square(3))
# print(square(2))
# print(square(5))


# n=int(input())
# for i in range(n):
#     for j in range(n):
#         print("*",end="  ")
#     print()

# n=int(input())
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()    

# n=int(input())
# for i in range(n):
#     for j in range(i,n):
#         print("*",end=" ")
#     print()    


# n=int(input())
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print("*",end=" ")  
#     print()          
# n=int(input())
# for i in range(n):
#     for j in range(i+1):
#         print("",end=" ")
#     for j in  range(i,n) :
#         print("*",end="")  
#     print()     


# n=int(input())
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i+1):
#         print("*",end="   ")
#     print()   


# n=int(input())
# for i in range(n):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i):
#         print("*",end=" ")
#     for j in range(i+1):
#         print("*",end=" ") 
#     print()


# n=int(input())
# for i in range(n):
#     for j in range(i+1):
#         print(" ", end=" ")
#     for j in range(i,n-1):
#         print("*",end=" ")
#     for j in range(i,n):
#         print("*",end=" ")
#     print()    


# n=int(input())
# for i in range(n-1):
#     for j in range(i,n):
#         print(" ",end=" ")
#     for j in range(i):
#         print("*",end=" ")
#     for j in range(i+1):
#         print("*",end=" ") 
#     print()
# for i in range(n):
#     for j in range(i+1):
#         print(" ", end=" ")
#     for j in range(i,n-1):
#         print("*",end=" ")
#     for j in range(i,n):
#         print("*",end=" ")
#     print()    



