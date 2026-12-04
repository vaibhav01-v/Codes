class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(self.name)
        print(self.age)

s=student("vaibhav",21)
print(s.show())       
        