def add(a,b):
    return a+b
def subtract(a,b):
    return a-b

def calculation(func,a,b):
    return func(a,b)

result1 =calculation(add,10,20)
result2 =calculation(subtract,20,30)
print(result1)
print(result2)