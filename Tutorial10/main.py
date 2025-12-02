"""Documentation: Taking Input from the User in Python
 Purpose:
To allow the program to receive data directly from the user during execution.

🔹 Syntax:
python
Copy code
input("Prompt message")
Returns user input as a string (even if the user types a number).

You must type cast the input if you need it as another type (e.g., int, float).
"""
# Type Casting Examples:
# python

int(input())     # Converts input to integer
float(input())   # Converts input to float
str(input())     # Keeps it as string (default)
# Sample code
# Taking a string input
name = input("Enter your name: ")
print("Hello,", name)

# Taking an integer input
age = int(input("Enter your age: "))
print("You will be", age + 1, "next year.")

# Taking a float input
marks = float(input("Enter your marks: "))
print("Your marks are:", marks)

# Taking multiple inputs in one line
x, y = input("Enter two numbers separated by space: ").split()
x = int(x)
y = int(y)
print("Sum:", x + y)
