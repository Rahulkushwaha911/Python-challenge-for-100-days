#Creating a class in python 
class Person:
    name="Rahul"
    occupation="Software Developer"
    salry=100000
    def info(self):
        print(f"{self.name} is a {self.occupation}.")
a=Person()#Creation of the object
b=Person()
a.name="Pappu"
print(a.name,a.occupation,a.salry)
a.info()
b.name="Sangita"
b.occupation="HR"
b.info()
print(b.salry)
# self keyword is as equivalent to the this keyword  in  C++
