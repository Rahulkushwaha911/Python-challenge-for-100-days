"""Multilevel level Inheritance in Python:
Multilevel inheritance is a type of inheritance in object-oriented programming language where a derived class inherits from another derived class. This type of inheritance allows you to build a hierachy of classes where one class builds upon another,leading to a more specialized class.

"""
#Sample program to demonstrate the multilevel inheritance in python 
class BaseClass:
    pass
class DerivedClass1(BaseClass):
    pass 
class DerivedClass2(BaseClass):
    pass
class Animal:
    def __init__(self,name,species):
      self.name=name
      self.species=species
    def ShowDetaials(self):
        print(f'Name:{self.name}')
        print(f'Speicies:{self.species}')

class Dog(Animal):
    def __init__(self, name, breed):
        Animal.__init__(self,name, species="Dog")
        self.breed=breed
    def ShowDetaials(self):
        Animal.ShowDetaials(self)
        print(f'Breed:{self.breed}')
class GoldenRetriever(Dog):
    def __init__(self, name, color):
        Dog.__init__(self,name, breed="GoldenReteriver")
        self. color=color
    def ShowDetaials(self):
        Dog.ShowDetaials(self)
        print(f'Color:{self.color}')  
o= GoldenRetriever('tommy',"Black")
o.ShowDetaials() 