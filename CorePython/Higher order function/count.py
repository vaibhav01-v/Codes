def add(a,b):
    return a+b
def sub(a,b):
    return a-b
def multiplication(a,b):
    return a*b
def division(a,b):
    return a/b
def cube(a,b):
        return a*a*a,b*b*b
def square(a):
    return a*a 
def calculation(fun,a=None,b=None):
    if b is None:
        return fun(a)
    return fun(a,b)

print(calculation(add,10,20))
print(calculation(sub,10,20))
print(calculation(multiplication,10,20))
print(calculation(division,10,20))
print(calculation(square,10))
print(calculation(cube,20,30))