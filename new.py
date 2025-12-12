# import module1


# print(module1.sum(2,4))
# print(module1.multiply(2,4))
# print(module1.subtract(2,4))
# print(module1.divide(2,4))
# print()
# a=[]
# for _ in range(3):
#     x=list(map(int, input().split()))
#     a.append(x)
# print()    
# b=[]  
# for _ in range(3):
#    y=list(map(int, input().split()))
#    b.append(y)
# z=[[0 for _ in range(3)]for _ in range(3)] 
# for i in range(3):
#     for j in range(3):
#         z[i][j]=a[i][j]+b[i][j]
# for row in z:
#     print(row)        


# f=open("geek.txt","r")
# print(f)

# Create and write to a basic file in Python

# Open a file named 'example.txt' in write mode
# with open('example.txt', 'w') as file:
#     file.write("Hello, Shivam! This is your first Python-generated file.\n")
#     file.write("You're doing great—keep building cool stuff!")

# print("File 'example.txt' created and written successfully.")
# file=open("example.txt","r")
# content=file.close()
# print(content)

# with open('example.txt',"r") as file:
#     print('Is closed?', file.closed)
# try:
#     file = open('example.txt','r')    
#     print(file.read())
#     print(file.closed)
# finally:
#     file.close()
# print(file.closed)

# with open("example.txt","a") as file:
#     file.write("hello,python\n")
#     file.write("file handling is easy with python.")
#     print("file written successfully")
# Append new content to the file
with open('example.txt', 'a') as file:
    file.write("\nThis is an appended line.")
    file.write("\nAppending more content for Shivam's learning journey!")
    with open('example.txt')

print("Content appended successfully.")
