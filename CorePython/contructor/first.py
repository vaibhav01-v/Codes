class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def show(self):
        print(self.name)
        print(self.age)

# s=student("vaibhav",21)
# print(s.show())       
        
        
        
        
class student:
    def __init__(self,name,age):
        self.name=name
        self.age=age
s=student("vaibhav",21)
s1=student("rahul",22)
print(s.name)
print(s1.name)



class employee:
    companyname="xyz"
    
    @classmethod
    def changecompany(cls,newname):
        cls.companyname=newname
    
employee.changecompany("abc")
print(employee.companyname)

print("=----------------------------------------------------")


class bank:
    bank="HDFC"
    
    
    def __init__(self,name,ammount):
        self.name=name
        self.ammount=ammount
    def showbalance(self):
        print(self.name)
        print(self.ammount)
    
    
    @classmethod
    def changeBank(cls,newbank):
        cls.bank=newbank    
        
      
      
b=bank("vaibhav",25000)
b.showbalance()           
bank.changeBank("SBI")
print(bank.bank)




print("=----------------------------------------------------")


class building:
    
    buildingname="sahyadri tower"
    
    def __init__(self,no,name,floor):
        self.no=no
        self.name=name
        self.floor=floor
    def showrenter(self):
        print(self.no)
        print(self.name)
        print(self.floor)
        
    @classmethod
    def changebuilding(cls,newname):
        cls.buildingname=newname
        
        
building.changebuilding("shivnery")        
print(building.buildingname)        
b=building(1,"vaibhav",101)
b.showrenter()
        











