count=0
with open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\count.txt","r") as f:
    data=f.read()
    for i in data:
        if i.isdigit():
            count+=1
print(count)