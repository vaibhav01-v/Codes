def smallestno(a,b,c):
    if a<=b and a<=c:
        return a
    elif b<=a and b<=c:
        return b
    else:
        return c
answer=smallestno(10,0,0)
print(answer)