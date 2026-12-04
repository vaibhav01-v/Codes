class employee:
    empid=101
    empname="vaibahv"
    empadress ="Pune"
    empsalary=120000
    
    def employeedata(self):
        print(self.empid)
        print(self.empname)
        print(self.empadress)
        print(self.empsalary)
emp=employee()
emp.employeedata()


print("-------------------------------------------------")
class student:
    id=101
    name="vaibhav"
    age=21
    course="bcs"
    
    def show(self):
        print(self.id)
        print(self.name)
        print(self.age)
        print(self.course)
    
s=student()
s.show()

print("-----------------------------------------------")

class car:
    brand="bmw"
    model=2010
    color="black"
    def show(self):
        print(self.brand)
        print(self.model)
        print(self.color)
c=car()
c.show()
