# def show(n):
#     fact=1
#     if(n==1):
#         return
#     fact=fact*n
#     print(fact)
#     show(n-1)
# show(5)



def show(n):
    if n==1:
        return
    # print(n)
    return n*show(n-1)
print(show(5))