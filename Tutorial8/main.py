"""TYPE CASTING IN PYTHON The conversion of one data type into other data type is known as type casting or type conversion in python."""
#There are Two types of type castin 
"""
1.Explict conversion(Explict type casting)
2.Implict conversion (Implicit type casting)"""
#HERE IS A SAMPLE PROGRAM TO DEMONSTRATE THE IDEA OF TYPE CASTING
# Implicit Type Casting
print("=== Implicit Type Casting ===")
a = 10        # int
b = 2.5       # float

result = a + b  # int + float → float (implicit conversion)
print("a (int):", a)
print("b (float):", b)
print("Result (a + b):", result)
print("Type of result:", type(result))  # <class 'float'>


# Explicit Type Casting
print("\n=== Explicit Type Casting ===")
x = 7.8       # float
y = int(x)    # manually cast float to int

print("x (float):", x)
print("y (int):", y)
print("Type of x:", type(x))    # <class 'float'>
print("Type of y:", type(y))    # <class 'int'>

# Casting string to int
s = "123"
n = int(s)

print("\ns (string):", s)
print("n (int):", n)
print("Type of s:", type(s))
print("Type of n:", type(n))
