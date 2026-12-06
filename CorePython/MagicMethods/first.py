class friction:
    def __init__(self,num,den):
        self.num=num
        self.den=den
    def __str__(self):
        return f"{self.num}/{self.den}"
    
    def __add__(self,other):
        newnum=self.num*other.den+self.den*other.num
        newden=self.den*other.den
        # print(newden)
        return friction(newnum,newden)
    
    def __sub__(self, other):
        newnum=self.num*other.den-self.den*other.num
        newden=self.den+other.den
        return friction(newnum,newden)
    
    def __mul__(self, other):
        newnum=self.num*other.num
        newden=self.den*other.den
        return friction(newnum,newden)
    def __truediv__(self, other):
        newnum=self.num*other.den
        newden=self.den*other.num
        return friction(newnum,newden)
f=friction(1,2)
print(f)

f1=friction(3,4)
print(f1)

print(f+f1)
print(f-f1)
print(f*f1)
print(f/f1) 