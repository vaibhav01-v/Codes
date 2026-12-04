# name="vaibhav arjun ghodake"
# file=open("C:/Users/HP/Desktop/Py/CorePython/fileHandling/hello.txt","w")
# demo=file.write(name,"a")
# print(demo)

file =open(r"C:\Users\HP\Desktop\Py\CorePython\fileHandling\student_records_100.xlsx","r")
data=file.read()
print(data) 
# data=file.readline()
# print(data)
# print(type(data))
file.close()
