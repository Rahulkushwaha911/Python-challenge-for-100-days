class Parent:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def showDetails(self):
        print(self.name, self.age)

class Child(Parent):
    def __init__(self, name, age):
        super().__init__(name, age)  # calling parent class constructor
        self.language = "Python"

    def languageDetails(self):
        super().showDetails()  # calling parent class method
        print(f"The default language is {self.language}")

# Creating object of Child class with required arguments
child_obj = Child("Rahul", 22)
child_obj.languageDetails()
