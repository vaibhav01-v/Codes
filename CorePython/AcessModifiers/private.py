class student:
    def __init__(self):
        self.name="vaibhav"   # public
        self._marks=95      # protectd
        self.__age=21          #private 
    def show(self):
        print(self.name)
        print(self._marks)
        print(self.__age)
        
s=student()
print(s.name)  #it will access outside the class
print(s._marks)  #protect also accesesible outside the class
# print(s.__age)  # it cannot access outside the class

print(s._student__age)  # it will use using name mangling

s.show()

