#Decorators in python 
"""Python decorators are a powerful and versatile tool that allow you to modify the behviour of the functions and methods.
They are a way to extend the funcionality of a function or method without modifying its source code."""
"""A decorator is a funtion that takes another funciton as an argument and returns a new function that modifies the behavior of the original funciton.The new function is often referred to as "decorated" function."""
# Sample program to understand the concept of the decorators
def greet(fx):
    def mfx(*args,**kwargs):
        print("Good morning,sir!!!")
        fx(*args,**kwargs)
        print("Thanks for using this function.")
    return mfx
@greet
def hello():
    print("Hello Rahul sir.")
@greet
def add(a,b):
    print(f"Sum of{a}+{b}is {a+b}")
hello()
# Both are equivalent syantax upper one and lower one
greet(hello())
add(3,4)
#Another sample program to show the pratical use case of decorators
import logging

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(message)s')

# Decorator to log function calls
def log_function_call(func):
    def decorated_function(*args, **kwargs):
        logging.info(f"Calling {func.__name__} with args={args}, kwargs={kwargs}")
        result = func(*args, **kwargs)
        logging.info(f"{func.__name__} returned {result}")
        return result
    return decorated_function

@log_function_call
def my_function(a, b):
    return a + b

my_function(3, 4)
