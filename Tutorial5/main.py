#COMMENTS,ESCAPE SEQUENCE NAD PRINT IN PYTHON
"""Python comments
A comment is a part of the coding file that the programmer does not want to execute, rather than the programmer use it to either explain a block or to avoid the execution of a specific part of the program while testing. """
""" SINGLE LINE COMMENT
Example:# This is single line comment."""
#This line not executed by the compiler 
"""This is an example of multiline comment."""
#Example program to demonstrate the comment concepts
#function to find the factorial of the numbers
def factorial(n):
    if (n==1 or n==0):
        return 1
    else:
        return n*factorial(n-1)
#function call
print(factorial(5))
# Some escape sequence character with examples 
print('\'Ram is a good boy.\'')
print('\n')
print("Hari\tRahul")
print(object)
#Some other parameters on print statement
"""
1.object(s):Any object, and as many as you like will be converted into string before printed.
2.sep="seperator"
3.end="end"
4.file:- An object with a write method. Default is sys.stdout. 
=>The parameters 2 and 4 are optional."""