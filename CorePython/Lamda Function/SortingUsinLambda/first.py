students = [
    ("Rahul", 75),
    ("Amit", 90),
    ("Sneha", 85)
]

print(type(students))

students.sort(key=lambda x:x[1])
print(students)