count=0
file=open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\hello.txt","r")
data=file.readlines()
for i in data:
    count +=1
print(count)
file.close()