# Q1.
# Write a Python program that takes a string input and:
# - Converts it to lowercase
# - Counts how many times the letter 'e' appears
# - Prints the result

# n=input()
# print(n.lower())
# print(n.count("e"))

# Q2.
# Write a program to check if a given string is a palindrome (reads the same forward and backward) using slicing.

# 🧠 1. List Comprehension
# Q1: Write a Python program using list comprehension to create a list of all numbers between 1 and 50 that are divisible by 4 and not divisible by 6.
# Here are more coding questions based on List Comprehension, map/filter/reduce, Two-Dimensional Lists, and Jagged Lists — perfect for practice or assessments:

# 🧠 List Comprehension
# Q1: Create a list of all perfect squares between 1 and 100 using list comprehension.
# Q2: Write a program to generate a list of all lowercase vowels found in a given string using list comprehension.
# Q3: Use list comprehension to create a list of tuples where each tuple contains a number and its cube for numbers from 1 to 10.

# 🔧 2. map(), filter(), reduce()
# Q2: Given a list of integers, use map() to cube each number, filter() to keep only cubes greater than 100, and reduce() to calculate the product of those filtered values.

# 🧮 3. Two-Dimensional Lists
# Q3: Create a 3x3 matrix using nested lists. Write a program to print the diagonal elements and calculate their sum.

# n= [x for x in range(1,51) if x % 4==0 and x % 6 != 0]
# print(n)

# n=[x**2 for x in range(1,11)]
# print(n)


# # Input string
# text = "Programming in Python is fun and educational."

# # List comprehension to extract lowercase vowels
# vowels = [char for char in text if char in 'aeiou']
# print(vowels)

# List comprehension to create (number, cube) tuples
# def cube(n):
#     return n*n*n
# integers = [1,2,3,4,25,50]

# cubic = map(cube, integers)
# print(list(cubic))

# greaterthan = filter(lambda x: x>100, cubic)

# print(list(greaterthan))
# n=[x**2 for x in range(1,101) if x % 2==0]
# print(n)


# email = ["yahoo@gmail.com", "google@gmail.com", "facebook@gamil.com"]
# x = [s.split("@")[2] for s in email]
# print(x)

# x=[n*9/5+32 for n in range(1,10)]
# print(x)


# list1 = ["shivam", "shekhar", "krish4"]
# x = list(map(str.upper, list1))
# print(x)


# n=int(input())
# x=int(input())
# filter=list(filter(ifx>=50))
# print(filter)



# students = [
#     {"name": "Shivam", "marks": 82},
#     {"name": "Shekhar", "marks": 74},
# ]

# marks = list(filter(lambda student: student["marks"] > 75, students))
# print(marks)

# students =["shivam","jaupdeep","shekhar","Akshyat"]
# x=list(filter(lambda names:names.startswith"A",students))
# print(x)
# b=["shivam","Armaan"]
# abc = ["shivam", "jaupdeep", "shekhar", "Akshyat"]
# x = list(filter(lambda x: x.startswith("A"), b))
# print(x)
# from functools import reduce
# b=[1,2,3,34,5]
# x=reduce(lambda x,y : x*y, b)
# print(x)

# from functools import reduce
# A=["SHIVAM","ABCDEFGGHJHJ"]
# b=["shivamluthra","Armaaan","shekharattwal"]
# x=reduce(lambda x,y:x if len(x)>len(y) else y,A)
# print(x)

# a=[1,2,3]
# b=[2,3,4]
# x=[]
# for i in range(matrix(a)):



# A = [[1, 2]]
# B = [[5, 6]]
# result = [[0, 0]]
# for i in range(len(B)):
#     for j in range(len(A[0])):
#         result[i][j] = A[i][j] + B[i][j]
# for row in result:
#     print(row)    




# a=[[1,2,3]]
# b=[[2,3,4]]
# x=[[0,0,0]]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         x[i][j]=a[i][j]+b[i][j]
# for row in x:
#     print(row)        



# a=[[1,2,3]]
# b=[[2,2,3]]
# x=[[0,0,0]]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         x[i][j]=a[i][j]+b[i][j]
# for row in x:
#     print(row)   


# a = [[1, 2, 3]]
# x = [[0] for b in range(len(a[0]))]

# for i in range(len(a)):
#     for j in range(len(a[0])):
#         x[j][i] = a[i][j]

# for row in x:

#     print(row)         



# a=[[2,4,5]]
# b=[[0] for b in range(len(a[0]))]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         b[j][i]=a[i][j]
# for row in b:
#     print(*row)   


# jagged list
# rows=int(input("enter no.of students"))
# for i in range(rows):
#     columns=int(input("enter no. of columns"))
# Jagged list to store marks of students

# tuples

# n=int(input("enter no. of students"))
# marks=[]
# for i in range(n):
#     column=int(input("no of subjects"))
#     row=[]
#     for j in range(column):

# x=[x**2 for x in range(1,11) if x%2==0]
# print(x)

# def palindromes(s):
#     s=s.lower().replace(" ","")
#     return s == s[::-1]
# word="radar"
# if palindromes(word):
#     print("it is palindrome")
# else:
#     print(it is not palindrome)    
# from functools import reduce        
# n=list(map(int,input().split()))
# x=list(filter(lambda x : x%2 !=0,n))
# y=reduce(lambda i,j : i+j,x)
# # print(y)
# text="world"
# vowels=[char for char in text if char in'aeiou']
# print(vowels)

# text = "world"
# vowels = [char for char in text if char in 'aeiou']
# print(vowels)

# x=[('a',1),('b',2)]
# y=list(filter(lambda z: lenz,x))
# print(y)

# from collections import Counter

# string = "cbcb"
# result = list(Counter(string).items())
# print(result)

# string = input("Enter a string: ")
# x = set()
# y = ""

# for char in string:
#     if char not in x:
#         x.add(char)
#         y += char

# print(y)

# t=tuple(map(int,input().split()))
# mn,mx = min(t),max(t)
# i,j = t.index(mn),t.index(mx)
# lst=list(t)
# lst[i],lst[j] = lst[j],lst[i]
# print(tuple(lst))

# string= input("enter a string:").lower().split()
# print(sorted(set(string)))    

# x=set(map(int,input().split))
# y=set(map(int,input().split))
# print(sorted(x&y))

# a=[[2,34,5]]
# b=[[1,2,3]]
# c=[[2,5,6]]
# x=[[0,0,0]]
# for i in range(len(a)):
#     for j in range(len(a)[0]):
#         x[i][j]=a[i][j][0:0]+b[i][j][1:1]+c[i][j][2:2]
# for row in p:
#     print(p)

# list=[]
# l1=int(input(""))
# list.append(l1)
# print(list)

# x="....shivam luthra"
# x.strip(" .")
# print(x)

# x=int(input("enter no.of students:"))
# y=input("name:")
# z=int(input("enter marks:"))
# p={}
# x.append(p)
# y.append(p)
# z.append(p)
# print("x","y","z")


# n=int(input())
# students={}
# for i in range(n):
#     name=input().split()
#     students[name[0]]=(int(name[1])+int(name[2]))/2
# print(students)
# for key in students:
#     print(key,students[key]) 



# list=list(map(int(input().split())))
# s=int(input)
# list.append(s)
# print(list)
# print(list.count(3))

# list = list(map(int, input().split()))
# s = int(input())
# list.append(s)
# print(list)
# print(list.count(3))

# Problem (Bloom: Remember→Apply):
# Given an integer n, print a Python list of squares of all
# even numbers from 1 to n (inclusive), in increasing
# order.
# Input Format
# Line 1: int n (n ≥ 0)
# Output Format
# Python list of integers (e.g., [4, 16])
# Reference Solution
# n = int(input().strip())
# print([i*i for i in range(2, n+1, 2)])

# n = int(input())
# print([i*i for i in range(2, n+1, 2)])


# Q2. Celsius to Fahrenheit with map (Rounded)
# Problem (Bloom: Remember→Apply):
# Convert space-separated Celsius values to Fahrenheit
# using map. Round each to 1 decimal and print as a
# Python list in the same order.
# Input Format
# Line 1: space-separated floats
# Output Format
# Python list of floats
# cel=list(map(float,input().split()))
# print([round((c*9/5)+32,1)for c in cel])


# # # Input: "0, 20, 37, 100"
# cel = list(map(float, input("Enter Celsius values: ").strip().split(',')))
# fahrenheit = [round(c * 9 / 5 + 32) for c in cel]
# print(fahrenheit)


# c_vals = list(map(float, input().split()))
# print([round((c*9/5)+32, 1) for c in c_vals])

# Q3. Keep Palindromes with filter (Case-Sensitive)
# Problem (Bloom: Understand→Apply):
# Given space-separated words, keep only palindromes
# (case-sensitive). Print the Python list in input order.
# Input
# Line 1: words

# Chitkara University, Punjab
# Output
# Python list of strings
# p=input().split()
# print([c for c in p if c==c[::-1]])

# words = input().split()
# print([w for w in words if w == w[::-1]])

# Read input
# text = input()

# # Create a dictionary to count non-space characters
# freq = {}

# for char in text:
#     if char != ' ':  # Ignore spaces
#         freq[char] = freq.get(char, 0) + 1

# # Convert to sorted list of (char, count) pairs
# result = sorted(freq.items())

# # Output the result
# print(result)

# Input dimensions
# rows = int(input("Enter number of rows: "))
# cols = int(input("Enter number of columns: "))

# # Input first matrix
# print("Enter elements of Matrix A:")
# A = []
# for i in range(rows):
#     row = list(map(int, input().split()))
#     A.append(row)

# # Input second matrix
# print("Enter elements of Matrix B:")
# B = []
# for i in range(rows):
#     row = list(map(int, input().split()))
#     B.append(row)

# # Add matrices
# result = []
# for i in range(rows):
#     row = []
#     for j in range(cols):
#         row.append(A[i][j] + B[i][j])
#     result.append(row)

# # Display result
# print("Sum of matrices:")
# for row in result:
#     print(row)

# print("elements of matrix a")  
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)  
# print("elemts of matrix b")
# b=[]
# for _ in range(3):
#     y=list(map(int,input().split()))
#     b.append(y)  
# z=[[0 for _ in range(3)] for _ in range(3)]
# for i in range(len(a)):
#         for j in range(len(a[0])):
#             z[i][j]=a[i][j]+b[i][j] 
# print("sum of matrix")             
# for row in z:
#     print(row)  
# 
# print("")
# a=[]
# for _ in range(4):
#     x=list(map(int,input().split()))
#     a.append(x) 
# print("") 
# b=[]   
# for _ in range(4):
#     y=list(map(int,input().split()))
#     b.append(y)
# z=[[0 for _ in range(4)] for _ in range(4)]  
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         z[i][j]=a[i][j]+b[i][j] 
# print("sum") 
# for row in z:
#     print(row) 
# a=[[1,2,3],[2,3,4],[2,4,3]] 
# b=[[2,2,3],[1,2,3],[1,2,3]] 
# c=[[0 for _ in range(len(a[0]))] for _ in range(len(a))]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         c[i][j]=a[i][j]+b[i][j]
# for row in c:
#     print(row) 
# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split())) 
#     a.append(x)
# print("") 
# b=[] 
# for _ in range(3): 
#     y=list(map(int,input().split()))
#     b.append(y)
# z=[[0 for _ in range(3)]for _ in range(3)] 
# for i in range(3):
#     for j in range(3):
#         for k in range(3):
#             z[i][j]+=a[i][k]*b[k][j] 
# for row in z:
#     print(row)
# print("")            
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# result=[[a[j][i]for j in range(3)]for i in range(3)] 
# print("transpose")
# for row in result:
#     print(row)
# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")    
# b=[]
# for _ in range(3):
#     q=list(map(int,input().split()))
#     b.append(q)
# z=[[0 for _ in range(3)]for _ in range(3)]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         z[i][j]=a[i][j]-b[i][j]
# print("substraction")
# for row in z:
#     print(row)        


# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# result=all(a[i][j]==a[j][i] for i in range(3)for j in range(3))
# print("symmetric" if result else "not smmetric")  

            
# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# result=sum(a[i][i]for i in range(3))
# result2=sum(a[i][2-i]for i in range(3)) 
# print("main",result)
# print("dl",result2)   


# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# scaler=int(input("enter value:")) 
# z=[[a[i][j] * scaler for j in range(3)] for i in range(3)]
# for row in z:
#     print(row)



# n= map(int, input().split())
# print("......")
# m= map(int, input().split())
# mat = [list(map(int, input().split())) for _ in range(3)]
# print([sum(row) for row in mat]) 


# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")
# b=[] 
# for i in range(len(a)):
#     s=0
#     for j in range(len(a[i])):
#         s+=a[i][j]
#     b.append(s)
# print("row sum")
# for row in b:
#     print(row)        

# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")  
# b=[] 
# for j in range(len(a[0])):
#     s=0
#     for i in range(len(a)):
#         s +=a[i][j]
#     b.append(s)
# print("")
# for coln in b:
#     print(coln)    


# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")  
# b=[] 
# for i in range(len(a)):
#     s=0
#     for j in range(len(a[i])):
#         s +=a[i][j]
#     b.append(s)
# print("")
# for coln in b:
#     print(coln)    
# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")
# b=[]
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         if i == 0 or i == len(a) - 1 or j == 0 or j ==len(a[0]) - 1:
#             b.append(a[i][j])
# border_sum=sum(b)
# print("")
# print("sum",border_sum) 
# print("")
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")
# element=int(input("enter element:")) 
# found=False
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         if(a[i][j]) == element:
#             print(f"element found in row{i},coulmn{j}")
#             found = True
# if not found:
#     print("element not found")  \
# print("")
# a=[]
# for _ in range(3):
#     z=list(map(int,input().split()))
#     a.append(z) 
# print("")  
# odd =0 
# even =0
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         if (a[i][j]) % 2==0:
            
#             even += 1
#         else:
            
#             odd +=1 
# print(f"even count:{even}")
# print(f"odd count:{odd}")
# 
#  
# 
# 
#            
# n=int(input())
# if n>0:
#     square=[x**2 for x in range(1,n+1) if x%2==0]
#     print(square)
# else:
#     print("invalid code")    
# words=input().split()
# vowels=["a","e","i","o","u"]
# x=[y for y in words if y[0].lower() in vowels]
# print(x)


# n= int(input())
# w=[x for x in range(1,n+1) if x%3==0]
# print(w)


# s=input().strip()
# x={ch:s.count(ch) for ch in set(s)}
# print(x)

# x=list(map(int,input().split()))
# f_temp=[round(9/5*c +32,2) for c in x]
# print(f_temp)

# n=int(input())
# y=[x**2 for x in range(2,n+1,2)]
# print(y)

# nums=list(map(int,input().split()))
# print([x**2 for x in nums if x%3==0])

# x=list(map(int,input().split()))
# y=[z for z in x if z>=50]
# print(y)


# raw=[1,2,3,4,70,80,90]
# curved = list(map(lambda s: min(s + 5, 100), raw))
# passed = list(filter(lambda s: s >= 40, curved))
# print(curved)
# print(passed)

# x=[1,2,3,4,5,6,7,8,99,101]
# is_prime=
# y=list(filter(is_prime,x))
# print(y)


# classa=list(map(int,input().split()))
# classb=list(map(int,input().split()))
# marks=[classa,classb]
# total=len(classa)+len(classb)
# print(total)

# classa=list(map(int,input().split()))
# classb=list(map(int,input().split()))
# r=[classa, classb]
# for row in r:
#     print(row)

# from functools import reduce
# x=list(map(int, input().split()))
# print(reduce(lambda a,b:a+b,(y for y in x if y%2),0))


# s=input()
# seen,out=set(),[]
# for ch in s:
#     if ch not in seen:
#         seen.add(ch)
#         out.append(ch)
# print("".join(out))
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x)
# print("")
# for row in x:
#     print(x)   
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x) 
# print("")
# b=[]
# for _ in range(3):
#     y=list(map(int,input().split()))
#     b.append(y)
# z=[[0 for _ in range(3)]for _ in range(3)]    
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         z[i][j]=a[i][j]+b[i][j]
# for row in z:
#     print(row) 
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x) 
# print("")
# b=[]
# for _ in range(3):
#     y=list(map(int,input().split()))
#     b.append(y)
# z=[[0 for _ in range(3)]for _ in range(3)]    
# for i in range(len(a)):
#     for j in range(len(a[0])):
#         z[i][j]=a[i][j]-b[i][j]
# for row in z:
#     print(row)    
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x) 
# print("")
# b=[]
# for _ in range(3):
#     y=list(map(int,input().split()))
#     b.append(y)
# z=[[0 for _ in range(3)]for _ in range(3)]    
# for i in range(3):
#     for j in range(3):
#         for k in range(3):
#             z[i][j]+=a[i][k]*b[k][j]      
# for row in z:
#     print(row)  
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x) 
# z=[[0 for _ in range(3)]for _ in range(3)]    
# for i in range(3):
#     for j in range(3):
#         z[i][j]=a[j][i]             
# for row in z:
#     print(row) 
# print("")    
# a=[]
# for _ in range(3):
#     x=list(map(int,input().split()))
#     a.append(x) 
# main=0
# sec=0    
# for i in range(3):
#     main+=a[i][i] 
#     sec+=a[i][2-i]             
# print(main) 
# print(sec)
# print("")
# a = []
# for _ in range(3):
#     row = list(map(int, input().split()))
#     a.append(row)

# print("Row sums:")
# for i in range(1):
#     print(sum(a[i]))
# print("")
# a = []
# for _ in range(3):
#     row = list(map(int, input().split()))
#     a.append(row)

# print("Row sums:")
# for j in range(3):
#     colsumn=0
#     for i in range(3):
#         colsumn+=a[i][j]
#     print(colsumn)    

# k=int(input())
# a=[]
# for _ in range(k):
#     x=list(map(int,input().split()))
#     a.append(x)
# for i in range(k):
#     rowsum=0
#     for vals in a[i]:
#         rowsum+=vals
#     print(rowsum)

# k=int(input())
# a=[]
# for _ in range(k):
#     x=list(map(int,input().split()))
#     a.append(x)
# for i in range(k):
#     rowsum=0
#     for vals in a[i]:
#         rowsum-=vals
#     print(rowsum)

# k=int(input())
# a=[]
# for _ in range(k):
#     x=list(map(int,input().split()))
#     a.append(x)
# flat=[]
# for row in a:
#     for val in row:
#         if val not in flat:
#             flat.append(val)
# flat.sort()
# print(flat)    
# classA = list(map(int, input().split()))
# classB = list(map(int, input().split()))
# marks = [classA, classB]
# total = len(classA) + len(classB)
# print(total)
# s=input()
# char=[c for c in s if c!=" "]
# z=sorted(set(char))
# print([(c, char.count(c))for c in z])
# w=input().split()  
# print(sum(1 for c in w if c and c[0].isupper()))          
# s = input()
# v = "aeiouAEIOU"
# s = s.replace(v, "*")
# print(s)1edswew

# a = set(input().lower().split())
# b = set(input().lower().split())
# print(sorted(a ^ b))

# t=tuple(map(int,input().split()))
# if not  t:
#     print(())
# else:
#     mn,mx=min(t),max(t)
#     i,j=t.index(mn),t.index(mx)
#     lst=list(t)
#     lst[i],lst[j]=lst[j],lst[i]
#     print(tuple(lst)) 
# c=int(input())
# x={} 
# for _ in range(c):
#     parts=input().split()
#     name=parts[0]
#     m1,m2,m3=map(int,parts[1:4])
#     x[name]=m1+m2+m3 
# print(x)
# n=int(input())
# if n%2==0:
#     print("even")
# else:
#     print("odd")
# N=int(input())
# for n in range(5,15):
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")    

# n=list(map(int,input().split()))
# x=[]
# for i in n:
#     if i%2==0:
#         x.append(i)
# print(",".join(map(str,x)))        
                
# x=int(input()) 
# y=int(input())
# for i in range(x,y+1):

# a=[]
# x=list(map(int,input().split()))
# a.append(x)
# b=[]
# y=list(map(int,input().split()))
# b.append(y)
# if a%2==0:
#     print(a.count(even))
# elif b % 2!=0:
#     print(b.count(odd))

# x=list(map(int,input().split()))
# d={"even":0 ,"odd":0}
# for i in x:
#     if i%2==0:
#         d["even"]+=1
#     else:
#         d["odd"]+=1    
#  print(d)


# x=list(map(int,input().split()))
# list1=[]
# list2=[]

# for i in x:
#     if i%2==0:
#         list1.append(i)
#         sum1 = sum(list1)
#     else:
#        list2.append(i)
#        sum2 = sum(list2) 
# d={}
# d["even"]=sum1
# d["odd"]=sum2  
# print(d)             
#  
    
# x=list(map(int,input().split()))
# list1=[]
# list2=[]
# for i in x:
#     if i%2==0:
#         list1.append(i)
#         list1.sort()
#     else:
#         list2.append(i)
#         list2.sort() 
# print(list1)
# print(list2)  
# x=list(map(int,input().split())) 
# list1=[]  
# list2=[] 
# for i in x:
#     if i%2==0:
#         list1.append(i) 
#         list1.sorted(set())
#     else:
#         list2.append(i)
#         list2.sorted(set()) 
# print(list1) 
# print(list2)             
# Welcome message
# print("👋 Welcome to Python Programming!")

# # Check Python version
# import sys
# print("Python version:", sys.version)

# #basic arithmetic
# a=3
# b=5
# print("sum=",a+b)
# print("subs=",a-b)
# print("multiplication=",a*b)
# print("division=",a/b)

# n=int(input("enter a number"))
# m=int(input("enter a second number"))
# print("total=",n+m)
# # Variables of different data types
# integer_var = 10
# float_var = 3.14
# string_var = "Hello"
# bool_var = True
# list_var = [1, 2, 3]
# tuple_var = (4, 5, 6)
# set_var = {7, 8, 9}
# dict_var = {"a": 1, "b": 2}
# none_var = None

# # Print types
# print(type(integer_var))
# print(type(float_var))
# print(type(string_var))
# print(type(bool_var))
# print(type(list_var))
# print(type(tuple_var))
# print(type(set_var))
# print(type(dict_var))
# print(type(none_var))

# # Conversions
# print(int(float_var))       # float → int
# print(float(integer_var))   # int → float
# print(str(integer_var))     # int → string
# print(bool(0))              # int → bool (0 = False)

# # Arithmetic operators

# a = 5
# b = 2
# print(a + b)   # addition
# print(a - b)   # subtraction
# print(a * b)   # multiplication
# print(a / b)   # division
# print(a % b)   # modulus
# print(a ** b)  # exponentiation
# print(a // b)  # floor division

# # Comparison operators
# print(a == b)   # equal
# print(a != b)   # not equal
# print(a > b)    # greater
# print(a < b)    # less
# print(a >= b)   # greater or equal
# print(a <= b)   # less or equal

# # Logical operators
# x = True
# y = False
# print(x and y)  # AND
# print(x or y)   # OR
# print(not x)    # NOT

# # Assignment operators
# c = 10
# c += 5   # add and assign
# print(c)
# c -= 3   # subtract and assign
# print(c)
# c *= 2   # multiply and assign
# print(c)
# c /= 4   # divide and assign
# print(c)
# c %= 3   # modulus and assign
# print(c)

# -------------------------------
# Travel Fare Calculator
# -------------------------------

# Input values
# age = int(input("Enter your age: "))
# is_weekend = input("Is it weekend? (yes/no): ").lower()

# # -------------------------------
# # Using if/elif statements
# # -------------------------------
# if age < 5:
#     fare = 0   # Free for toddlers
# elif age < 18:
#     fare = 50  # Child fare
# elif age < 60:
#     fare = 100 # Adult fare
# else:
#     fare = 70  # Senior discount

# # Weekend discount: 20% off
# if is_weekend == "yes":
#     fare = fare * 0.8

# print("Fare using if/elif:", fare)

# # -------------------------------
# # Using match-case statements (Python 3.10+)
# # -------------------------------
# match age:
#     case a if a < 5:
#         fare2 = 0
#     case a if a < 18:
#         fare2 = 50
#     case a if a < 60:
#         fare2 = 100
#     case _:
#         fare2 = 70

# # Weekend discount: 20% off
# match is_weekend:
#     case "yes":
#         fare2 = fare2 * 0.8
#     case "no":
#         pass

# print("Fare using match-case:", fare2)

# Define the fare calculation function
# def calculate_fare(age, is_weekend):
#     if age < 5:
#         fare = 0.00
#     elif age < 18:
#         fare = 60.00
#     elif age < 60:
#         fare = 120.00
#     else:
#         fare = 90.00

#     if is_weekend:
#         fare *= 0.8  # 20% discount

#     return fare

# # List of test cases
# test_cases = [
#     (10, True),
#     (45, False),
#     (67, True),
#     (4, False)
# ]

# # Loop through and print results
# for age, weekend in test_cases:
#     day = "weekend" if weekend else "weekday"
#     fare = calculate_fare(age, weekend)
#     print(f"Fare for a {age}-year-old on a {day}: ${fare:.2f}")


# -------------------------------
# Travel Fare Calculator
# -------------------------------

# def calculate_fare_if(age, is_weekend):
#     # Age-based fare using if/elif
#     if age < 6:
#         fare = 0.00
#     elif age < 18:
#         fare = 60.00
#     elif age < 60:
#         fare = 120.00
#     else:
#         fare = 90.00

#     # Weekend discount: 20% off
#     if is_weekend:
#         fare *= 0.8

#     return fare


# def calculate_fare_match(age, is_weekend):
#     # Age-based fare using match-case (Python 3.10+)
#     match age:
#         case a if a < 6:
#             fare = 0.00
#         case a if a < 18:
#             fare = 60.00
#         case a if a < 60:
#             fare = 120.00
#         case _:
#             fare = 90.00

#     # Weekend discount: 20% off
#     match is_weekend:
#         case True:
#             fare *= 0.8
#         case False:
#             pass

#     return fare


# # -------------------------------
# # Sample test cases
# # -------------------------------
# test_cases = [
#     (10, True),   # 10-year-old on weekend
#     (45, False),  # 45-year-old on weekday
#     (65, True),   # 65-year-old on weekend
#     (5, False)    # 5-year-old on weekday
# ]

# print("---- Using if/elif ----")
# for age, weekend in test_cases:
#     day = "weekend" if weekend else "weekday"
#     print(f"Fare for a {age}-year-old on a {day}: ${calculate_fare_if(age, weekend):.2f}")

# print("\n---- Using match-case ----")
# for age, weekend in test_cases:
#     day = "weekend" if weekend else "weekday"
#     print(f"Fare for a {age}-year-old on a {day}: ${calculate_fare_match(age, weekend):.2f}")


# Using a while loop

# num = 7
# i = 1
# print("multiplication table of 7 using while loop")
# while i <= 10:
#     print(f"{num} x {i} = {num * i}")
#     i += 1

# limit = 25

# # --- Using break ---
# sum_break = 0
# print("\nSumming even numbers with break:")
# for i in range(2, limit + 1, 2):   # loop only over even numbers
#     if sum_break + i > 40:
#         print("Sum exceeded 40. Breaking loop.")
#         break
#     sum_break += i
#     print(f"Adding {i}, current sum: {sum_break}")
# print("Final sum:", sum_break)


# # --- Using continue ---
# sum_continue = 0
# skip_value = 14
# print(f"\nSumming even numbers up to {limit}, skipping {skip_value}:")
# for i in range(2, limit + 1, 2):   # loop only over even numbers
#     if i == skip_value:
#         print(f"Skipping {skip_value}.")
#         continue
#     sum_continue += i
# print("Final sum (excluding 14):", sum_continue)


# # Using a for loop
# num = 9
# print(f"Multiplication table for {num} (for loop):")
# for i in range(1, 11):
#     print(f"{num} * {i} = {num * i}")


# # Using a while loop
# num = 7
# i = 1
# print("multiplication table of 7 using while loop")
# while i <= 10:
#     print(f"{num} x {i} = {num * i}")
#     i += 1


# limit = 25

# # --- Using break ---
# sum_break = 0
# print("\nSumming even numbers with break:")
# for i in range(2, limit + 1, 2):   # loop only over even numbers
#     if sum_break + i > 40:
#         print("Sum exceeded 40. Breaking loop.")
#         break
#     sum_break += i
#     print(f"Adding {i}, current sum: {sum_break}")
# print("Final sum:", sum_break)

# # --- Using continue ---
# sum_continue = 0
# skip_value = 14
# print(f"\nSumming even numbers up to {limit}, skipping {skip_value}:")
# for i in range(2, limit + 1, 2):   # loop only over even numbers
#     if i == skip_value:
#         print(f"Skipping {skip_value}.")
#         continue
#     sum_continue += i
# print("Final sum (excluding 14):", sum_continue)







# # Printing a right-angled triangle pattern
# rows = 6
# print("\nRight-angled triangle pattern:")
# for i in range(1, rows + 1):
#     for j in range(i):
#         print("* ", end="")
#     print()

# # Printing an inverted right-angled triangle pattern
# rows = 6
# print("Inverted right-angled triangle pattern:")
# for i in range(rows, 0, -1):
#     for j in range(i):
#         print("* ", end="")
#     print()


# import math
# import random

# # -------------------------------
# # 1. Functions using math module
# # -------------------------------
# def circle_area(radius):
#     return math.pi * radius ** 2

# def square_root(number):
#     return math.sqrt(number)

# print("Circle area (r=5):", circle_area(5))
# print("Square root of 16:", square_root(16))


# # -------------------------------
# # 2. Functions using random module
# # -------------------------------
# def random_number():
#     return random.randint(1, 100)   # random integer between 1 and 100

# def random_choice():
#     items = ["apple", "banana", "cherry"]
#     return random.choice(items)

# print("Random number (1-100):", random_number())
# print("Random fruit:", random_choice())


# # -------------------------------
# # 3. Recursive function
# # -------------------------------
# def factorial(n):
#     if n == 0 or n == 1:
#         return 1
#     return n * factorial(n - 1)

# print("Factorial of 5:", factorial(5))


# # -------------------------------
# # 4. Lambda with map and filter
# # -------------------------------
# numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9]

# # map: square each number
# squares = list(map(lambda x: x ** 2, numbers))
# print("Squares:", squares)

# # filter: keep only even numbers
# evens = list(filter(lambda x: x % 2 == 0, numbers))
# print("Even numbers:", evens)



# # 1. List Creation
# grocery_list = ["rice", "butter", "jam", "grapes"]
# print("Initial grocery list:", grocery_list)

# # 2. Indexing
# print("First item:", grocery_list[0])
# print("Last item:", grocery_list[-1])

# # 3. Slicing
# print("Items from index 1 to 3:", grocery_list[1:3])
# print("All items except the first:", grocery_list[1:])

# # 4. Append
# grocery_list.append("paneer")
# print("After appending 'paneer':", grocery_list)

# # 5. Extend
# grocery_list.extend(["tomatoes", "spinach"])
# print("After extending with more items:", grocery_list)

# # 6. Insert
# grocery_list.insert(2, "curd")
# print("After inserting 'curd' at index 2:", grocery_list)

# # 7. Index
# print("Index of 'jam':", grocery_list.index("jam"))

# # 8. Count
# grocery_list.append("rice")
# print("Count of 'rice':", grocery_list.count("rice"))

# # 9. Sort
# grocery_list.sort()
# print("Sorted grocery list:", grocery_list)

# # 10. Reverse
# grocery_list.reverse()
# print("Reversed grocery list:", grocery_list)

# # 11. Pop
# print("Removed item using pop():", grocery_list.pop())
# print("List after pop():", grocery_list)

# print("Removed item at index 2:", grocery_list.pop(2))
# print("List after popping index 2:", grocery_list)

# # 12. Nested Lists
# shopping_cart = [
#     ["dairy", ["butter", "curd", "paneer"]],
#     ["vegetables", ["grapes", "tomatoes", "spinach"]],
#     ["grains", ["rice"]]
# ]
# print("Nested shopping cart:", shopping_cart)
# print("Dairy items:", shopping_cart[0][1])


# # 1. Create 2D list of student marks
# student_marks = [
#     [75, 88, 92, 85],
#     [80, 79, 84, 90],
#     [68, 74, 70, 72],
#     [95, 89, 93, 96]
# ]
# print("Original 2D list:", student_marks)

# # 2. Totals and averages for each student (row-wise)
# student_totals = [sum(marks) for marks in student_marks]
# student_averages = [round(sum(marks)/len(marks), 2) for marks in student_marks]

# print("Student Totals:", student_totals)
# print("Student Averages:", student_averages)

# # 3. Transpose the list (rows → columns)
# transposed_marks = [list(x) for x in zip(*student_marks)]
# print("Transposed 2D list:", transposed_marks)

# # 4. Totals and averages for each subject (column-wise)
# subject_totals = [sum(subject) for subject in transposed_marks]
# subject_averages = [round(total/len(subject_marks), 2) 
#                     for total, subject_marks in zip(subject_totals, transposed_marks)]

# print("Subject Totals:", subject_totals)
# print("Subject Averages:", subject_averages)

# x="hello world"
# print(x.capitalize())
# print(x.upper())
# print(x.lower())
# print(x.strip())
# print(x.replace("world","shivam"))
# print(x.find("world"))
# print(x.index("hello"))
# print(x.count("h"))
# print(x.startswith(""))
# print(x.endswith(""))
# print(x.split())

# from datetime import date

# # Registered students (set ensures uniqueness)
# registered_students = {"Shivam", "Me", "Singh", "Ravi"}

# # Dictionary to store attendance records
# # Key = date (tuple), Value = set of present students
# attendance_records = {}

# # --- Mark attendance ---
# def mark_attendance(attendance_date, present_students):
#     # Convert date to tuple (immutable)
#     date_tuple = (attendance_date.year, attendance_date.month, attendance_date.day)
#     # Only keep valid students
#     present_set = set(present_students) & registered_students
#     attendance_records[date_tuple] = present_set
#     print(f"Attendance marked for {attendance_date}: {present_set}")

# # --- Get absent students ---
# def get_absent_students(attendance_date):
#     date_tuple = (attendance_date.year, attendance_date.month, attendance_date.day)
#     if date_tuple in attendance_records:
#         present = attendance_records[date_tuple]
#         absent = registered_students - present
#         return absent
#     return registered_students

# # --- Get perfect attendance ---
# def get_perfect_attendance():
#     if not attendance_records:
#         return set()
#     # Start with all students, keep only those present every day
#     perfect = registered_students.copy()
#     for present in attendance_records.values():
#         perfect &= present
#     return perfect

# # --- Attendance summary ---
# def get_attendance_summary():
#     summary = {student: 0 for student in registered_students}
#     for present in attendance_records.values():
#         for student in present:
#             summary[student] += 1
#     print("\nAttendance Summary:")
#     for student, count in summary.items():
#         print(f"{student}: Attended {count} time(s)")

# # -------------------------------
# # Example Usage
# # -------------------------------
# mark_attendance(date(2025, 11, 15), ["Shivam", "Ravi", "Guest"])
# mark_attendance(date(2025, 11, 16), ["Me", "Singh", "Shivam"])
# mark_attendance(date(2025, 11, 17), ["Shivam", "Me", "Singh", "Ravi"])

# print("\nAbsent on 2025-11-16:", get_absent_students(date(2025, 11, 16)))
# print("Students with perfect attendance:", get_perfect_attendance())
# get_attendance_summary()


# import random

# # Step 1: Write questions to a file
# with open("quiz.txt", "w") as f:
#     f.write("What color is the sky?|blue\n")
#     f.write("How many legs does a spider have?|8\n")
#     f.write("What is 2 + 2?|4\n")

# # Step 2: Read questions back
# with open("quiz.txt", "r") as f:
#     questions = f.readlines()

# # Step 3: Shuffle and play
# random.shuffle(questions)
# score = 0

# for q in questions:
#     question, answer = q.strip().split("|")
#     user_answer = input(question + " ")
#     if user_answer.lower() == answer.lower():
#         print("✅ Correct!\n")
#         score += 1
#     else:
#         print(f"❌ Wrong! Correct answer: {answer}\n")

# # Step 4: Save score to file
# with open("score.txt", "w") as f:
#     f.write(f"Your score: {score}/{len(questions)}")

# # Step 5: Use seek to read score again
# with open("score.txt", "r") as f:
#     f.seek(0)  # move cursor to start
#     print("📊 Final Result:")
#     print(f.read())

# # Base class
# class Product:
#     def __init__(self, name, price):
#         self.name = name
#         self.price = price

#     def __str__(self):   # String representation
#         return f"{self.name} - ₹{self.price}"

# # Derived class with method overriding
# class DiscountedProduct(Product):
#     def __init__(self, name, price, discount):
#         super().__init__(name, price)
#         self.discount = discount

#     def __str__(self):   # Override __str__
#         return f"{self.name} (Discounted) - ₹{self.price - self.discount}"

# # Basket class (iterable + operator overloading)
# class Basket:
#     def __init__(self):
#         self.items = []

#     def add(self, product):
#         self.items.append(product)

#     def __iter__(self):   # Make iterable
#         return iter(self.items)

#     def __add__(self, other):   # Overload +
#         new_basket = Basket()
#         new_basket.items = self.items + other.items
#         return new_basket

# # Example usage
# p1 = Product("Milk", 50)
# p2 = DiscountedProduct("Bread", 40, 5)

# basket1 = Basket()
# basket1.add(p1)

# basket2 = Basket()
# basket2.add(p2)

# combined = basket1 + basket2

# print("🛒 Basket Items:")
# for item in combined:
#     print(item)


# # Base class
# class Animal:
#     def __init__(self, name):
#         self.name = name

#     def speak(self):   # Method to override
#         return "Some sound"

# # Derived class (method overriding)
# class Dog(Animal):
#     def speak(self):   # Override speak()
#         return "Woof!"

# # Another derived class
# class Cat(Animal):
#     def speak(self):
#         return "Meow!"

# # Group class (iterable + operator overloading)
# class Zoo:
#     def __init__(self):
#         self.animals = []

#     def add(self, animal):
#         self.animals.append(animal)

#     def __iter__(self):   # Make iterable
#         return iter(self.animals)

#     def __add__(self, other):   # Overload +
#         new_zoo = Zoo()
#         new_zoo.animals = self.animals + other.animals
#         return new_zoo

# # Example usage
# dog = Dog("Buddy")
# cat = Cat("Kitty")

# zoo1 = Zoo()
# zoo1.add(dog)

# zoo2 = Zoo()
# zoo2.add(cat)

# combined = zoo1 + zoo2   # Operator overloading

# print("🐾 Animals in combined zoo:")
# for animal in combined:   # Iterable
#     print(f"{animal.name} says {animal.speak()}")


                                    # 1 que vowels
# s=input("")
# for v in "aeiouAEIOU":
#     s=s.replace(v,"*")
# print(s)
                                    # 2nd que even no. in lists
# x=[]
# v=list(map(int,input().split()))
# for i in v:
#     if i%2==0:
#         x.append(i)
# print(x)        
                                    # 3rd que multiplication table
# n=int(input(""))
# for i in range(1,11):
#     print(f"{n}*{i}={n*i}")
                                    
                                    
                                    
# 4th que count palindrome
# n=input("")
# if n==n[::-1]:
#     print("it is palindrome")
# else:
#     print("not palindrome")

                                    # 5 que find factorial  

# n=int(input(""))
# result=1
# for i in range(1,n+1):
#     result *=i    
# print(result)

# 6 que sum of digits

# 7 find largest no.
# n=list(map(int,input().split()))
# x=max(n)
# print(x)

# units=int(input())
# bill=0
# if units<=100:
#     bill=units*5
# elif units<=200:
#     bill=(100*5)+(units-100)*7  
# else:
#     bill=(100*5)+(100*7)+(units-200)*10 
# print(bill)  

# a=[]  
# b=int(input()) 
# for i in range(b):
#     x=int(input())
#     a.append(x)
# print(min(a)) 

# n=int(input())
# if n==n[::-1]:
#     print("palindrome")

# else:
#     print("not palindrome")    
# n=int(input())
# orig=n 
# rev=0
# while n>0:
#     lastdigit=n%10
#     rev=rev*10+lastdigit
#     n=n//10
# if orig==rev:
#     print("palindrome")  
# else:
#     print("not palindrome")      

# while True:
#     n = int(input("Enter a number: "))
#     if n <= 0:
#         break
#     else:
#         print(n)   
 
# x=int(input())
# n=map(int,input())
# for i in range(x):
#     if n<0:
#         break


# n = int(input("Enter number of inputs: "))
# li = []
# for i in range(n):
#     x = int(input())
#     if x > 0:
#         li.append(x)
# print(*li)

# def student(name,age):
#     print("name:",name +",","age:",age)
# name=input()
# age=int(input())
# student()
# Q1. Pass/Fail Result Checker (If–Else)
# Problem Statement:
# A college declares a student “PASS” if their marks in all 3 subjects are at least 40. Otherwise, the student is “FAIL”.
# Write a program that reads marks of 3 subjects and prints PASS or FAIL.
# Input Format:
# •	One line with 3 integers: m1 m2 m3
# Output Format:
# •	A single word: PASS or FAIL

# m1,m2,m3=map(int,input().split())
# if m1>=40 and m2>=40 and m3>=40:
#     print("pass")
# else:
#     print("fail")    

# Q2. Discount Calculator (If–Elif–Else)
# Problem Statement:
# A shop gives discounts based on purchase amount:
# •	amount ≥ 5000 → 20% discount
# •	2000 ≤ amount < 5000 → 10% discount
# •	amount < 2000 → no discount
# Print the final amount after discount.
# Input Format:
# •	One integer: purchase amount
# Output Format:
# •	Final amount to be paid (float or integer is okay)

# p=float(input())
# if p>=5000:
#     discount=0.20*p
# elif p>2000:
#     discount=0.10*p 
# else:
#     discount=0 
# final_amount=p-discount
# print(final_amount) 

# Q3. Day Type Using match Statement
# Problem Statement:
# Given a number from 1 to 7, print whether it is a “Weekday” or “Weekend”.
# 1 → Monday, 2 → Tuesday, …, 7 → Sunday.
# Assume 6 and 7 are weekends, others are weekdays. Use match.
# Input Format:
# •	One integer: d (1–7)
# Output Format:
# •	Weekday or Weekend

# d = int(input())
# match d:
#     case 6|7:
#         print("weekend")
#     case 1|2|3|4|5:
#         print("weekday")
#     case _:
#         print("invalid")

# Q4. Even Numbers Printer (while Loop)
# Problem Statement:
# Write a program that reads an integer N and prints all even numbers from 2 to N (inclusive) using a while loop.
# Input Format:
# •	One integer N
# Output Format:
# •	Even numbers from 2 to N, each on a new line

# n=int(input())
# i=2
# while i<=n:
#     print(i)    
#     i+=2


# Q5. Sum of First N Natural Numbers (for Loop)
# Problem Statement:
# Write a program to find the sum of first N natural numbers using a for loop.
# Input Format:
# •	One integer N
# Output Format:
# •	One integer: the sum


# Q6. Positive, Negative or Zero (Nested If)
# Problem Statement:
# Given an integer, print if it is Positive, Negative, or Zero using nested if.
# Input Format:
# •	One integer x
# Output Format:
# •	One word: Positive, Negative or Zero

# n=int(input())
# if n>=0:
#     if n==0:
#         print("zero")
#     elif n>0:
#         print("positive")    
# else:
#     print("negative")

# Q7. Star Rectangle Pattern (Nested Loops)
# Problem Statement:
# Print an R × C rectangle of stars using nested for loops.
# Input Format:
# •	First line: integer R (rows)
# •	Second line: integer C (columns)
# Output Format:
# •	R lines, each with C stars (*) separated by a space

# r=int(input())
# c=int(input())
# for i in range(r):
#     for j in range(c):
#         print("*",end=" ")
#     print()    

# Q8. Right Triangle Pattern (range and Nested for)
# Problem Statement:
# Print a right triangle of stars of height N.
# Input Format:
# •	One integer N
# Output Format:
# •	i-th line has i stars (*) for i from 1 to N


# c=int(input())
# for i in range(1,c+1):
#     for j in range(i):
#         print("*",end=" ")
#     print()  


# Q9. Skip Multiples of 3 (continue)
# Problem Statement:
# Print numbers from 1 to N but skip all multiples of 3 using continue.
# Input Format:
# •	One integer N
# Output Format:
# •	Numbers from 1 to N (except multiples of 3), each on a new line

# n=int(input())
# for i in range(1,n+1):
#     if i%3==0:
#         continue
#     print(i)

# Q10. Stop at Negative (break)
# Problem Statement:
# You are given N integers. Print them one by one, but stop as soon as you see a negative number (don’t print that negative number).
# Input Format:
# •	First line: integer N
# •	Next line: N integers
# Output Format:
# •	Printed integers until (but not including) the first negative
# x=int(input())
# n=int(input())
# for i in range(n):
#     if x<0:
#         break
#     else:
#         print(x)

# Q11. Placeholder Loop (pass)
# Problem Statement:
# Write a program that reads N and prints all numbers from 1 to N.
# Inside the loop, if the number is exactly 5, use pass (do nothing extra, just still print the number).
# Input Format:
# •	One integer N
# Output Format:
# •	Numbers from 1 to N, each on a new line

# n=int(input())
# if n==5:
#     pass
# for i in range(1,n+1):
#     print(i)

# Q12. Simple Adder Function (Defining & Calling)
# Problem Statement:
# Write a function add_numbers(a, b) that returns the sum of two numbers.
# Read two integers, call the function, and print the result.
# Input Format:
# •	Two integers a and b (same line)
# Output Format:
# •	One integer: a + b

# def add_numbers(a,b):
#     return a+b
# print(add_numbers(4,4))       

        
# Q13. Student Info Printer (Keyword Arguments)
# Problem Statement:
# Create a function print_student(name, age) that prints Name: <name>, Age: <age>.
# Call the function using keyword arguments.
# Input Format:
# •	First line: name (string, no spaces)
# •	Second line: age (integer)
# Output Format:
# •	Line: Name: <name>, Age: <age>
# Sample Test Case 1 – Input
# Riya
# 15
# Output
# Name: Riya, Age: 15
# Sample Test Case 2 – Input
# Arjun
# 20
# Output
# Name: Arjun, Age: 20

# def print_student(name,age):
#     print("Name:",name+", ""Age:",age)
# name=input()  
# age=int(input())
# print_student(name=name , age=age)

# Q14. Power Calculator (Default Argument)
# Problem Statement:
# Write a function power(base, exp=2) that returns base raised to exp.
# If the exponent is not provided, it should square the base.
# Input Format:
# •	First line: integer base
# •	Second line: integer exp (may be 0 or more)
# Output Format:
# •	One integer: base**exp
# Sample Test Case 1 – Input
# 5

# (Second line is empty – only Enter pressed)
# Output
# 25
# Sample Test Case 2 – Input
# 2
# 5
# Output
# 32
# Easy Solution:
# N = int(input())
# nums = list(map(int, input().split()))

# even_squares = [x*x for x in nums if x % 2 == 0]
# print(*even_squares)

a,b=map(int,input().split())
matrix=[]
for _ in range(a):
    row=list(map(int,input().split()))
    matrix.append(row)
for c in range(b):
    s=0
    for row in range(a):
        s+=matrix[row][c]
    print(s)    