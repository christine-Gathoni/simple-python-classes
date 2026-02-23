class Rectangle:
    def __init__(self, length=10, width=5):
        self.length = length
        self.width = width

    def calculate_area(self):
        area = self.length * self.width
        print(f"Area: {area} sq units")


rect1 = Rectangle()
rect1.calculate_area()


l = float(input("Enter length: "))
w = float(input("Enter width: "))
rect2 = Rectangle(l, w)
rect2.calculate_area()