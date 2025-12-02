"""Magic/Dunder Methods in Python:
"""
from employee_Class import employee
class employee1:
    name="Rahul"
    occupation="Devloper"
    def __len__(self):
        i=0
        for c in self.name:
            i+=1
        return i
e=employee1()
print(e.name)
print(len(e))
print(len(e.name))
#Creating the object of the imported class
e1=employee("Tanuj","Developer")
e1()
print(str(e1))
# the given repr method is only called when there is no str method
print(repr(e1))
