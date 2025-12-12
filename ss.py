# x = int(input("enter no 1"))
# y = int(input("enter no 2"))
# operator = input("enter operator(+,*,/,-,//)")
# match operator:
#     case"+":
#         print("addition",x+y)
#     case"-":
#         print("substraction",x-y)
#     case"*":
#         print("multiplication",x*y)
#     case"/":
#         print("division",x/y)
#     case"%":
#         print('remainder',x%y)
#     case"//":
#         print("floor division",x//y)
# total=0
# for i in range(1,11):
#     print(i)
#     total=total+i

# print(total)    
# print("hello")
# i=1
# x=int(input("enter no :"))
# while i<=10:
#     print(x*i)
#     i+=1
# i=1
# x=int(input("enter no x :"))
# factorial=1

# for i in range(1,x+1) :
#     factorial *=i   

# print(f"factorial of {x} is {factorial}")    
# x=1
# while x<=10:
#     print(x)
#     x=x+1
#int *float
# ant * str
# pi = 3.14159
# pi_str=str(pi)
# print("float str:", pi,pi_str,"(type",type(pi_str))
#str = int/float (only works if the string is numeric)
#  s_num ="123"
#  print("str int:", s_num,int(s_num))
#  print("str float;", s_num,float(s_num))
#   safe casting example with try/expect
#  for s in ["456","12.34","hello"]:
#      try:
#          print(f"trying int("{s}")",int(s)
#                except valueerror:
#                print(f"cannot convert "(s)" to int")

# def myfun(name):
#     print("hello",name)


# myfun("shivam")
# myfun("jashan")

# def myfun(frame,name):
#     print("hello",frame,name)


# myfun("shivam","luthra")
# myfun("jashan","bajwa")

# def myfun(frame,name="LI"):
#     print("hello",frame,name)


# myfun("shivam","luthra")
# myfun("jashan","bajwa")
# myfun(frame= "arush")

# def myfun(*args):
#     for arg in args:
#         print(arg)

# myfun("jagir","gagan","bhupinder","ravdeep")        

# def square(n):
#     return n*n
# x=int(input())
# s=square(x)
# print("square :",s)

# square=lambda n:n*n
# print(square(5))

# avg=lambda x,y: x+y/2
# print(avg(4,7))

# def myfun(fx,value):
#     return(7+fx(value))
# cube=lambda x:x*x*x
# print(myfun(cube,5))
# def fact(n):
#     if n==0:
#         return 1
#     else:
#         return fact(n-1)*n
    
# n=int(input())
# print("factorial:",fact(n))
# n=int(input("enter no:"))
# i=1
# while n>9:
#     print(n+n)
#     break
# n=int(input())
# for i in range(1,n+1):
#     for j in range(i):
#         print("*",end="")
#     print()     
# n=int(input())
# for i in range(n,0,-1):
#     for j in range(i):
#         print("*",end="")
#     print() 
# n=int(input())
# for i in range(1,n+1):
#     for j in range(n-i):
#         print(" ",end="")
#     for k in range(i):
#         print("*",end="")    
#     print() 
# n=int(input())
# for i in range(1,8):
#     for j in range(i,8):
#         print(" ",end="")
#     for k in range(i):
#         print("*",end="")    
#     print() 



# for i in range(8,0,-1):
#     for j in range(i,8):
#         print(" ",end=" ")
#     for k in range(i):
#         print("*",end=" ")    
#     print()

 
# for i in range(1,8):
#     for j in range(i,8):
#         print(" ",end=" ")
#     for k in range(2
# *i-1):
#         print("*",end=" ")    
#     print() 
# for i in range(8,0,-1):
#     for j in range(i,8):
#         print(" ",end=" ")
#     for k in range(2*i-1):
#         print("*",end=" ")    
#     print() 
# for i in range(1,8):
#     for j in range(i):
#         print(i,end=" ")
#     print()    
# for i in range(1,8):
#     for j in range(i):
#         print(chr(j+65),end="")
#     print()    
 
# n=int(input())
# for i in range(1,n+1):
#     for j in range(n):
#         if i==1 or i==0 or j==0 or 
# list=["apple","banana","cherry"]
# print(list)
# list=["apple","banana","cherry","banana","cherry"]
# print(list)
# list=["apple","banana","cherry","banana","cherry"]
# print(len(list))
# list1=["apple","banana","cherry"]
# list2=[1,2,3,4,5]
# list3=[True,False]
# list1=["apple","banana","cherry"]
# print(type(list1))
# list1=["apple","banana","cherry"]
# print(list1[1])
# list1=["apple","banana","cherry","kiwi","melon"]
# print(list1[:2])
# list1=["apple","banana","cherry","kiwi","melon"]
# print(list1[::-1])
# list=["apple","banana","cherry","kiwi","melon"]
# print(list[::2])
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist[1:3]=["blackcurrant","watermelon"]
# print(thislist)
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist.insert(2,"watermelon")
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist.append("apple")
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist.pop()
# print(thislist)
# thislist=["apple","banana","cherry","kiwi","melon"]
# thistuple=("kiwi","orange")
# thislist.extend(thistuple)
# print(thislist)
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist.clear()
# print(thislist)
# thislist=["apple","banana","cherry","kiwi","melon"]
# thislist.remove("banana")
# print(thislist)
# thislist=["apple","banana","cherry","kiwi","melon"]
# # thislist.pop(1)
# print(thislist)
# del thislist[0]
# thislist=["apple","banana","cherry","kiwi","melon"]
# for x in thislist:
#     print(x)
# l=[]
# n=int(input())
# for i in range(n):
#     ele=int(input())
#     l.append(ele)
# print(l)
l=[]
n=int(input())
for i in range(n):
    ele=int(input()) split(",")
    l.append(ele)
print(sum(l))

    









       

    
    
