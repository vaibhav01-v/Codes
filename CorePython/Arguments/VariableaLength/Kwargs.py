def data(**data):
    for i in data:
        i.endswith("e")
        print(i)
    return data
print(data(name="vaibhav",age=21,marks=25,complete=True,std=10))

