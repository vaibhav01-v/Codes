def odd(no):
    if no==31:
        return
    if no%2==0:
        print(no)
    odd(no+1)
odd(0)
