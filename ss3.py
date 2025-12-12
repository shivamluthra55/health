# def sum (n):
#   if n == 0:
#     return 0
#   return(n % 10) + sum (n//10)
# number=12345
# result=sum(number)
# print=(f"the sum of digits is{number}+{result}")


# Print first five natural numbers and their sum
# numbers = [1, 2, 3, 4, 5]
# total = sum(numbers)

# print("First five natural numbers:")
# for num in numbers:
#     print(num)

# print("Sum of these numbers:", total)


# n = int(input())
# a= input()
# sum=0
# for i in a.split(" "):
#     sum=sum+int(i)
#     print(sum) 



# find maximum and minimum
# find the smallest and largest entered in a list

# Ask the user to enter numbers separated by spaces
# user_input = input("Enter numbers separated by spaces: ")

# # Convert the input string into a list of integers
# num_list = list(map(int, user_input.split()))

# # Find the maximum and minimum values
# maximum = max(num_list)
# minimum = min(num_list)

# # Display the results

# print("Minimum value:", minimum)
# print("Maximum value:", maximum)



# list=[1,2,56,76,87,8,9]
# list.sort()
# print(max(list))
# print(min(list))


# list=[1,2,56,76,87,8,9]
# list.reverse()
# print(list)


# numbers = [1, 2, 56, 76, 87, 8, 9]
# numbers.reverse()

# for num in numbers:
#     print(num)


# list=[1,2,56,76,87,8,9]
# list.sort()
# (max(list))
# (min(list))
# for num in list:
#     print(num)


# list=[1,2,3,4,5,6,7,5,6,3,2,4,]
# list.count()
# print(list)


# names = ["Shivam", "Aryan", "Shivam", "Priya", "Shivam"]
# count_shivam = names.count("Priya")
# print("priya appears", count_shivam, "times.")

# list=[1,2,3,4,4,3,2,1,0]
# count=list.count(4)
# print("4 appears",count,"times")


# my_list = [1, 2, 2, 3, 4, 4, 5]
# x = list(set(my_list))
# print(x)


# list=[1,2,2,3,4,5,6,5,4,3,2,1]
# x = (set(list))
# print(x)

# list=[1,2,3,4,5,6]
# squared=[x**2 for x in list]
# print(squared)


# numbers = [2, 4, 6, 8]
# squared = [x**2 for x in numbers]
# print(squared)


# numbers = [10, 15, 22, 33, 40, 55, 60]

# # Separate lists for odd and even
# even_numbers = []
# odd_numbers = []

# for num in numbers:
#     if num % 2 == 0:
#         even_numbers.append(num)
#     else:
#         odd_numbers.append(num)

# # Print results
# print("Even numbers:", even_numbers)
# print("Odd numbers:", odd_numbers)


# x=("shivam","jaupdeep","akshyat","harjot")
# y=(100,95,90,35)
# for i in range(0,4):
#     if i >=40:
#         print("pass")
#     else :
#         print("fail")


# names = input().split('')
# marks = list(map(int, input().split(' ')))

# for i in range(len(names)):
#     if marks[i] >= 40:
#         print(names[i], "passed")
#     else:
#         print(names[i],"failed")

# n=int(input())
# y=input()
# list1=[]
# list2=[]
# for i in y.split(" "):
#     list1.append(i)
# s=int(input())
# a=input()
# for j in a.split(" "):
#     list2.apped(j) 
# for i in range(len(list1)):
#     if list1[i] in list2:
#         print(list1[i],end = " ")
   

# n = int(input())  
# items = input().split() 
# prices = list(map(int, input().split())) 
# discounts = list(map(int, input().split()))  


# for i in range(n):
#     finalprice = prices[i] * (100 - discounts[i]) / 100
#     print(f"{items[i]}: ₹{finalprice:.2f}")
      
# 

# if __name__ == '__main__':
#     n = int(input())
#     if 1 <= n <= 20:
#         for i in range(n, 21):
#             print(i**2)


def is_leap(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)

year = int(input("Enter a year: "))
if is_leap(year):
    print("Yes, it's a leap year!")
else:
    print("No, it's not a leap year.")