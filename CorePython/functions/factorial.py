n=int(input("Enter the no : ...."))
# factorial=1
def factorialCount(n,factorial=1):
    for i in range(1,n+1):
        factorial *=i
    print(factorial) 
    return factorial
factorialCount(n)
# fact=1
# for i in range(1,n+1):
#     fact =fact*i
# print(fact)