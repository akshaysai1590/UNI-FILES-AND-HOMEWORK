from abc import ABC, abstractmethod

class Polygon(ABC):
    @abstractmethod
    def get_dimensions(self):
        pass
    
    @abstractmethod
    def calculate_area(self):
        pass

class Triangle(Polygon):
    def __init__(self, base, height):
        self.base = base
        self.height = height
    
    def get_dimensions(self):
        return f"Base: {self.base}, Height: {self.height}"
    
    def calculate_area(self):
        return 0.5 * self.base * self.height

class Rectangle(Polygon):
    def __init__(self, length, width):
        self.length = length
        self.width = width
    
    def get_dimensions(self):
        return f"Length: {self.length}, Width: {self.width}"
    
    def calculate_area(self):
        return self.length * self.width

choice = input("Enter shape (triangle/rectangle): ").lower()

if choice == "triangle":
    base = float(input("Enter base: "))
    height = float(input("Enter height: "))
    triangle = Triangle(base, height)
    print(triangle.get_dimensions())
    print(f"Area: {triangle.calculate_area()}")
elif choice == "rectangle":
    length = float(input("Enter length: "))
    width = float(input("Enter width: "))
    rectangle = Rectangle(length, width)
    print(rectangle.get_dimensions())
    print(f"Area: {rectangle.calculate_area()}")
else:
    print("Invalid choice")

