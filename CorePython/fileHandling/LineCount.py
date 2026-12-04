count=1
with open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\hello.txt",'r') as f:
    data=f.readline()
    for i in data:
        count+=1
    print(count)
