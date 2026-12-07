class A:
    def __init__(self):
        print("contrutor A...")
class B(A):
    def __init__(self):
        super().__init__()
        print("contructor B..")
        
b=B()
