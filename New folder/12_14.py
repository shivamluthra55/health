# 🔹 1. Defining and Calling Functions
def greet(name):
    print("Hello,", name)

greet("Shivam")

# 🔹 2. Types of Arguments

# Required Argument
def required_arg(city):
    print("City:", city)

required_arg("Patiala")

# Keyword Argument
def keyword_arg(name, age):
    print("Name:", name, "| Age:", age)

keyword_arg(age=22, name="Shivam")

# Default Argument
def default_arg(language="Python"):
    print("Language:", language)

default_arg()
default_arg("HTML")

# Variable-Length Argument (*args)
def variable_args(*skills):
    print("Skills:")
    for skill in skills:
        print("-", skill)

variable_args("HTML", "CSS", "Python")

# Variable-Length Keyword Argument (**kwargs)
def variable_kwargs(**info):
    for key, value in info.items():
        print(f"{key}: {value}")

variable_kwargs(name="Shivam", hobby="Coding", level="Advanced")

# 🔹 3. Scope Rules

global_var = "Global"

def scope_demo():
    local_var = "Local"
    print("Inside function:", local_var)
    print("Accessing global:", global_var)

scope_demo()
# print(local_var)  # ❌ Error: local_var not accessible outside

# Global Statement
def modify_global():
    global global_var
    global_var = "Modified Global"
    print("Inside function:", global_var)

modify_global()
print("Outside function:", global_var)

# 🔹 4. Passing Arguments

# Call by Value (immutable types like int, str)
def change_value(x):
    x = x + 10
    print("Inside function:", x)

num = 5
change_value(num)
print("Outside function:", num)  # Original remains unchanged

# Call by Reference (mutable types like list)
def modify_list(lst):
    lst.append("New Item")
    print("Inside function:", lst)

my_list = ["Item1"]
modify_list(my_list)
print("Outside function:", my_list)  # List is modified

# 🔹 5. Recursive Function
def factorial(n):
    if n == 0:
        return 1
    else:
        return n * factorial(n - 1)

print("Factorial of 5:", factorial(5))

# 🔹 6. Lambda Expressions
square = lambda x: x * x
print("Square of 4:", square(4))

add = lambda a, b: a + b
print("Sum:", add(10, 20))

# Lambda with map
nums = [1, 2, 3, 4]
squared = list(map(lambda x: x**2, nums))
print("Squared list:", squared)