students = [
    ("Rahul", 75),
    ("Amit", 85),
    ("Sneha", 90),
    ("Priya", 65)
]
print(type(students))
names=list(map(lambda a:a[0],students))
marks=list(map(lambda b:b[1],students))
print(names,marks)