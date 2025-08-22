# Refactorizado LSP
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod
    def area(self) -> int:
        pass

class Rectangle(Shape):
    def __init__(self, w: int, h: int):
        self._w = w
        self._h = h
    def area(self) -> int:
        return self._w * self._h

class Square(Shape):
    def __init__(self, side: int):
        self._side = side
    def area(self) -> int:
        return self._side * self._side

def compute_area(shape: Shape) -> int:
    return shape.area()

if __name__ == "__main__":
    print(compute_area(Rectangle(5, 10)))  # 50
    print(compute_area(Square(10)))        # 100