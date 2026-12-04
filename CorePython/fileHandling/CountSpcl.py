count=0
with open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\specialCharacter.txt","r") as f:
    data=f.read()
    for i in data:
        if i.isalnum:
            count+=1
    print(count)