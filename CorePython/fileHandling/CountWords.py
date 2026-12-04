count=0
file=open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\pyton.txt","r")
data=file.read()
words=data.split()
for i in words:
    if i in words:
        count+=1
print(count)
file.close()