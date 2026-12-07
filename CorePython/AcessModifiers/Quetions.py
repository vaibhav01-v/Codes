# Practice Questions
# Try solving these questions:

# Q1. Create a class Employee with:
# - Public variable name
# - Protected variable _salary
# - Private variable __password
# Print all three variables.

# Q2. Create a parent class Vehicle with a protected variable _speed. Create a child class Car and access _speed.

# Q3. Create a class Bank with a private variable __balance. Create a method get_balance() to return the balance.

class Employee:
    def __init__(self):
        self.name="vaibhav"
        self._salary=25000
        self.__password=1233
        
    def show(self):
        print(self.name)
        print(self._salary)
        print(self.__password)
e=Employee()
print(e.name)
print(e._salary)
# print(e.__password) #it cannot accesible outside the class
print(e._Empoyee__password)
e.show()


