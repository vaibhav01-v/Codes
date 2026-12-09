class book:
    def __init__(self,id,name,title,author,availability,price):
        self.id=id
        self.name=name
        self.title=title
        self.author=author
        self.price=price
        self._availability=availability

    def show_details(self):
        print(self.id)
        print(self.author)
        print(self.name)
        print(self.price)
        print(self.title)
        print(self._availability)