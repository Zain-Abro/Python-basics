class Circle:
    def describe(self):
        print("This is a circle")


class Square:
    def describe(self):
        print("This is a square")


for shape in (Circle(), Square()):
    shape.describe()
