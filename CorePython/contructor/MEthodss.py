class calculatror:
    @staticmethod
    def square(num):
        return num*num
    
calculatror.square
print(calculatror.square(20))



class Mobile:
    def __init__(self,brand,price,discount):
        self.brand=brand
        self.price=price
        self.discount=discount
        
    def price_discount(self):
        # print((self.discount/self.price)*100)
        print((self.price*self.discount)/100)
        
m=Mobile("apple",1000,30) 
m.price_discount()       




class calculator:
    # def __init__(self,a,b):
    #     self.a=a
    #     self.b=b
    @staticmethod
    def addition(a,b):
        return a+b
    @staticmethod
    def sub(a,b):
        return a-b
    @staticmethod
    def multipication(a,b):
        
        return a*b
    @staticmethod
    def divide(a,b):
        return a/b
    
# calculator.addition

user =int(input("Enter the no"))
if user==1:
    print(calculator.addition(10,20))
elif user==2: 
    print(calculator.sub(10,20))
elif user==3:
    print(calculator.multipication(10,20))
elif user==4:
    print(calculator.divide(10,20))
# print(calculator.addition(10,20))



class Bank:
    def __init__(self,accountHolder,balance):
        self.accountHolder=accountHolder
        self.balance=balance
        
    def deposit(self):
        depositAmm=int(input("Enter your ammount.."))
        total= self.balance+depositAmm
        print(total)
    def withdraw(self):
        withdrawAmm=int(input("Enter you widraw ammount..."))
        if self.balance>0:
            return self.balance-withdrawAmm
    def checkBalance(self):
        if self.balance>0:
            print(self.balance)
        else :
            print("invalid ammount")
            
b=Bank("vaibhav",1000)
b.deposit()            
            
            
            