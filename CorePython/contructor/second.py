class productStore:

    storeName="jaihind store"
    count=0
    
    def __init__(self,name,price):
        self.name=name
        self.prince=price
    def traceProduct(self):
        print(self.name)
        print(self.prince)
        productStore.count+=1
    @classmethod    
    def changeName(cls,storename):
        cls.storeName=storename  
    @classmethod
    def getcount(cls):
        
        print(f"product count is : {cls.count}")

   
# productStore.changeName("shivnery")
print(productStore.storeName)
productStore.getcount() 
p=productStore("soap",20)
p.traceProduct()
p1=productStore("mobile",12000)
p1.traceProduct()
p2=productStore("phone",12000)
p2.traceProduct()
productStore.getcount()





print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")



class Person :
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def printPerson(self):
        print(self.name)
        print(self.age)

p=Person("vaibhav",21) 
p.printPerson()       



print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")

class company:
    
    companyName="TCS"
    @classmethod
    def changeCompany(self,newname):
        self.companyName=newname

company.changeCompany("wipro")
print(company.companyName)



print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")


class no:
    @staticmethod
    def check_even(num):
        if num%2==0:
            return num
        else :
            return False
    @staticmethod  
    def positiveNo(num):
        if num>0:
            return True
        else :
            return False       

    @staticmethod
    def primeNo(num):
        for i in range(2,num+1):
            count=0
            for j in range(1,num+1):
                if i %j==0:
                    count+=1
            if count==2:
                print(i,end=" ")
            
            # if num%i==0:
            #     count+=1
            #     print(num) 
        # if count==2:
        #     print({num},"even No")
        # else:
        #     print({num},"not even No")
                
    
    
    
    
n=no()
print(no.check_even(11))
print(no.positiveNo(20))
print(no.primeNo(30))        

        
        
print("++++++++++++++++++++++++++++++++++++++++++++++++++++++++++")


class student:
    college="SPPU"
    def __init__(self,name,age,marks):
        self.name=name
        self.age=age
        self.marks=marks
    
    def showstudents(self):
        print(self.name)
        print(self.age)
        print(self.marks)
    
    def checkResult(self):
        if self.marks>35:
            print(self.name)        
            print(self.age)        
            print(self.marks)        
        else:
            print("No student found....")
s=student("vaibhva ",21,50)
s.checkResult()


