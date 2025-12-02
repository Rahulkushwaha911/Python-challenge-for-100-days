"""Strings methods:
Python provides a set of built in methods that we can use to alter and modify the strings.
1.upper():-to convert the string into upper case.
2.lower():-to convert the string into lower case
3.strip():-to removes the any white spaces before and after the string.
4.rstrip():- to remove any trailing character like !,% etc.
5.replace("",""):-to replace all the occurences of a string with another string.
6.split():-to splits the given string at the specified instance and returns the seperated strings as list items.
7.cpaitalize():-used to turn the first character of the string to capital and the rest of the other character is turned to lower case. The string has no effect if the string has the first character already in uppercase. """
#These use of the strings methods with examples are
name="Rahul!!!!"
print(len(name))
print(name.upper())
print(name.lower())
name=" Rahul!!!! "
print(name.strip())
name="Rahul!!!!"
print(name.rstrip("!"))
print(name.replace("!","."))
var="Rahul,Shyam"
print(var.split(","))
statement="ram is a Good boy."
print(statement.capitalize())
# center():= method aligns the string to the center as per the parameters given by the user.
variable="Welcome to the family..."
print(len(variable))
print(len(variable.center(50)))
#count():-returns the number of the times the given value has occured within the given string
print(variable.count(" "))
#endswith():-to checks if the string ends with a given value.If yes, then return True,else return False
print(variable.endswith("!"))
print(variable.endswith("."))
# find():-searches for the first occurence of the given value and returns the index where it is present .If given value is absent from the string then it return -1.
print(variable.find("!"))
print(variable.find("e"))
print(variable.find("to"))
#index():-It returns the index of the item or character and gives the error if they does not present in the string
print(variable.index("to"))
#isalnum():- returns the True only if the entire string only consists of A-Z,a-z,0-9.If any other characters or punctuations are present, then it returns False
print(variable.isalnum()) 
c="HareKrishana"
print(c.isalnum())
# Another important method is isalpha()
print(c.isalpha())
print(variable.isalpha())
"""some other methods of the strings:
isprintable()
isspace()
islower()
istitle()
isupper()
startwith()
swapcase()
 """
print(variable.swapcase())
variable="introduction to python"
print(variable.title())


