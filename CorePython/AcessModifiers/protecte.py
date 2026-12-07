class student:
    def __init__(self):
        self._name="vaibhav"
        self._marks=65
    def show(self):
        print(self._name)
        print(self._marks)
class result(student):
    def resultt(self):
        print(self._name)
        print(self._marks)
r=result()
r.show()  # this is inherite class methodss
print(r._name)  #this is inherite class variables 
print(r._marks)        #this is inherite class variables
r.resultt()     #this is child class methodss