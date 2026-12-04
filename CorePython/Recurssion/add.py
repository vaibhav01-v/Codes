def add(num):
    if (num==0):  #this is base case
        return 0 
    else:
        return num+add(num-1)  #this is recursive case 
print(add(5))




def count(num):
    if (num==10):
        return
    print(num)
    count(num+1)
count(1)



def factorial(n):
    if (n==1):
        return 1
    else:
        return n*factorial(n-1)
result=factorial(5)
print(result)



def sum(count,num=10):
    if count==num:
        return 0
    return count+num(count+1)
print(sum())


