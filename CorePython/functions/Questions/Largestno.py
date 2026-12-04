def largestNo(a,b,c):
    if a>=b and a>=c:
        return a
    elif b>=a and b>=c:
        return b
    else:
        return c

result=largestNo(10,40,30)
print(result)
