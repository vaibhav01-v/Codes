nums=(1, 4, 9, 16, 25, 36, 49, 64, 81,100)
n=int(input("Enter the No for finding an element..."))
for i in (nums):
    if(i==n):
        print("found...")
        continue
    else:
        print("No is found...")
print(type(tuple))