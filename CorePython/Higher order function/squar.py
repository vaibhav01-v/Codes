def square(a):
    return a*a
def cube(a):
    return a*a*a
def calculation(func,a):
    return func(a)
print(calculation(square,5))
print(calculation(cube,4))