"""Single Inheritance:
Single inheritance is a type of inheritance where a class inherits properties and behaviours fram a singl parent class. This is the simplest and most common form of inheritance.
"""
#Sample program to demonstrate the concept of the single inheritance 
class person:
    def __init__(self,names,salary):
        self.name=names
        self.salary=salary
    def show_detials(self):
        print(f"The name of the employeeeis {self.name} and the salary is {self.salary}")
class employee(person):
    def __init__(self,name,salary):
        super().__init__(name,salary)
        self.language ="python"
    def Show_language(self):
        print(f"The default language is {self.language}")
# creating the object of the person
e1=person("Ram",400000)
e1.show_detials()
e2=employee("Hari",93939)
e2.show_detials()
e2.Show_language()


#Another sample program to the demonstrate the concept of the single inheritance
class Animal:
    def __init__(self,name,species):
        self.name=name
        self.species=species
    def makes_sound(self):
        print("Sound made by the animal:")
class Dog(Animal):
    def __init__(self, name, breed):
        super().__init__(name, species="Dogs")
        self.breed=breed
    def makes_sound(self):
        print("Bark!!!!")
a=Animal("genny","snake")
a.makes_sound()
b=Dog("patty","dogkeeper")
b.makes_sound()
print(b.species)