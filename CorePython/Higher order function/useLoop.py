# nums=[10,20,30,60]
# for i in nums:
#     result = 
square=[]
def squear(num):
    return num*num
def cube(num):
    return num*num*num
def calculate(num,operation):
    for i in num:
        result=operation(i)
    # return operation(num)
        square.append(result)
    print(square)
num=[10,11,12,13]
# calculate(num,cube)
calculate(num,squear)
