nums=[10, 55, 32, 75,90, 41,68]
largestno=list(filter(lambda a : a>50,nums))
smallestno=list(filter(lambda a : a<50,nums))
print(largestno)
print(smallestno)

numbers=[10, 55, 32, 75,90, 41,68]
cube=list(map(lambda a:a*a*a,smallestno))
print(cube)