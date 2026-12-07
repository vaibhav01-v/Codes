class Student:
    def __init__(self,name,age):
        self.name=name
        self.__age=age
    def get_age(self):
        return self.__age
    def set_age(self,age):
         self.__age=age
s=Student("vaibahv",21)
s.get_age()
print(s.get_age())
print(s.set_age(25))
print(s.set_age())
# print(s.get_age())
    