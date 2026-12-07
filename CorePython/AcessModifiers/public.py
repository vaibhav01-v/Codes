class student:
    def __init__(self):
        self.name="vaibhav"  #public modifiers 
    def show(self): # public methods
        print(self.name)
s1=student()

print(s1.name)
s1.show()