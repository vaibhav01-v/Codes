count=0
with open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\hello.txt",'r') as f:
    data=f.read()
    for i in data:
        if i in "aeiou":
            count +=1
    print(count)