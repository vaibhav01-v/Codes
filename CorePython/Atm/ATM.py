class atm:
    def __init__(self,ammount,pin):
        self.ammount=ammount
        self.pin=pin
    def checkpin(self):
        user =int(input("Enter your pin..."))
        if user==self.pin:
           print("correct pin")
        else:
            print("invalide pin") 
    def checkBalance(self):
        if self.checkpin():
            print("your balance is :",self.ammount)
    def deposit(self):
        user=int(input("Enter your ammount"))
        return user+self.ammount  
        
    def withdraw(self):
        withdrawammount=int(input("enter your ammont.."))
        return withdrawammount-self.ammount
    def changepin(self):
        print(self.ammount)
    
    
        while True:
            print("check pin\n")
            print("deposit ammount\n")
            print("withdraw ammount\n")
            print("check balance\n")
            
            choice=int(input("Enter your  choice..."))
            if choice==1:
                