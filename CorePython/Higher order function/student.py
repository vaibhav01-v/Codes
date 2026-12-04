def student1(marks,bonus):
    return marks+bonus
def student(marks,bonus):
    return marks+bonus
def count(func,marks,bonus):
    return func(marks,bonus)

print(count(student1,10,20))
print(count(student,10,25))