def sumNo(no):
    if no==1:
        return 1
    return no + sumNo(no-1)
    
result=sumNo(5)
print(result)
    