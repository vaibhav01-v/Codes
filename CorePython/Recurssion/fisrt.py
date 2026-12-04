def show(no):
    if no==101:
        return
    print(no,end=" ")
    show(no+1)
show(1)