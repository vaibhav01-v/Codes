# single inheritance

class Animal:
    def eat(self):
        print("Animal is eating..")
class birds(Animal):
    def birds(self):
        print("birds are flying....")
b=birds()
b.eat()
b.birds()



# multilevel inheritance 

class grandparents:
    def bike(self):
        print("grand parents have a old bike....")

class parent(grandparents):
    def parent(self):
        print("parents have simple bike....")
class son(parent):
    def son(self):
        print("son have  sport bike...")
        
s=son()
s.bike()
s.parent()
s.son()

print("----------------------------------------------------------------------------")

# multiple  inheritance 

class father:
    def drive(self):
        print(" I can drive easily ....")
        
class mother:
    def cook(self):
        print("i can cook food easily...")
class child(father,mother):
    def code (self):
        print("i can do code easily...")

d=child()
d.drive()
d.cook()
d.code()

print("----------------------------------------------------------------------------")

# hierachical inheritance

class teacher:
    def teach(self):
        print("I am a best teacher...")

class student1(teacher):
    def student1(self):
        print("yes teacher teach very good..")

class student2(teacher):
    def student2(self):
        print("teacher teach very bad....")


st=student1()
st.teach()
st.student1()

print("----------------------------------------------------------------------------")

stt=student2()
stt.teach()
stt.student2()