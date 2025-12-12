# 1. Python Environment Setup
# You can run this code in any Python IDE (like VS Code, PyCharm) or online (like Replit, Google Colab)

# 2. Identifiers
my_variable = "Hello, Shivam!"  # Valid identifier
_underscore_var = 42            # Valid
# 2cool = "Nope"                # Invalid: can't start with a number

# 3. Reserved Words
# These are keywords like: if, else, for, while, def, class, return, etc.
# You can't use them as variable names
# Example:
# def = "function"              # ❌ Invalid

# 4. Lines and Indentation
def greet(name):
    if name:
        print("Hello,", name)  # Proper indentation
    else:
        print("No name provided")

greet("Shivam")

# 5. Multi-line Statements
total = (10 +
         20 +
         30)  # Using parentheses to split across lines
print("Total:", total)

# 6. Comments
# This is a single-line comment

"""
This is a multi-line comment
used for documentation or explanation
"""

# 7. Quotation
single_quote = 'Single quotes'
double_quote = "Double quotes"
triple_quote = """Triple quotes for multi-line strings"""

# 8. Input/Output
name = input("Enter your name: ")  # Accepts user input
print("Welcome,", name)

# 9. Output Formatting (Integers and Strings)
age = 25
print("Your age is", age)
print("Formatted string: Name = {}, Age = {}".format(name, age))
print(f"Using f-string: Name = {name}, Age = {age}")

# -------------------------------
# 🔤 Fundamentals: Variables
# -------------------------------

# Simple variable
x = 10
y = "Python"

# Assigning multiple values
a, b, c = 1, 2, 3
print("Multiple values:", a, b, c)

# Output variables
print("x =", x)
print("y =", y)

# Global and Local Variables
global_var = "I'm global"

def scope_demo():
    local_var = "I'm local"
    print(local_var)
    print(global_var)  # Accessing global inside function

scope_demo()

# Modifying global variable inside function
def modify_global():
    global global_var
    global_var = "Modified globally"
    print(global_var)

modify_global()
print("Outside function:", global_var)