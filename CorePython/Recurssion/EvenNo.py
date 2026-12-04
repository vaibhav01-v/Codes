def evenNo(no):
    if no ==31:
            return
    if no%2==1:
        print(no)
    evenNo(no+1)
evenNo(1)