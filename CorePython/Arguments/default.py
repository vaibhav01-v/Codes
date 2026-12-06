def name(name,age=21):
    print(name,age)
name("vaibhav") #this is called default arguments
name("vaibhav",22) #the default paremeter will change the  value when call multiple time as we declare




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
            withdraw= self.balance-withdrawAmm
            print(withdraw)
        
    def checkBalance(self):
        if self.balance>0:
            print(self.balance)
        else :
            print("invalid ammount")
            
b=Bank("vaibhav",1000)
# b.deposit()         
b.withdraw()         