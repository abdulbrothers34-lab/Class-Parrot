#Create a Python program with a Parrot class that does these things:
# Add a class variable called species
# Create an __init__ method with name and age variables
# Make some Parrot objects
# Print the class variable
# Print the instance variables (name and age)

class Parrot:
    def __init__(self,name,age):
        self.name = name
        self.age = age
    def display(self):
        print(self.name)
        print(self.age)
pary = Parrot("parry",25)
pary.display()
