import math

class Figure:
    def dimension(self): 
        pass

    def perimetr(self): 
        return None

    def square(self): 
        return None

    def squareSurface(self): 
        return None

    def squareBase(self): 
        return None

    def height(self): 
        return None

    def volume(self): 
        pass

class Triangle(Figure):
    def __init__(self, a, b, c):
        self.a, self.b, self.c = a, b, c

    def dimension(self): 
        return 2

    def perimetr(self): 
        return self.a + self.b + self.c

    def square(self):
        p = self.perimetr() / 2
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))

    def volume(self): 
        return self.square()

class Rectangle(Figure):
    def __init__(self, a, b):
        self.a, self.b = a, b

    def dimension(self): 
        return 2

    def perimetr(self): 
        return 2 * (self.a + self.b)

    def square(self): 
        return self.a * self.b

    def volume(self): 
        return self.square()

class Trapeze(Figure):
    def __init__(self, a, b, c, d):
        self.a, self.b, self.c, self.d = a, b, c, d

    def dimension(self): 
        return 2

    def perimetr(self): 
        return self.a + self.b + self.c + self.d

    def square(self):
        x = ((self.a - self.b)**2 + self.c**2 - self.d**2) / (2 * (self.a - self.b))
        h = math.sqrt(self.c**2 - x**2)
        return (self.a + self.b) / 2 * h

    def volume(self): 
        return self.square()

class Parallelogram(Figure):
    def __init__(self, a, b, h):
        self.a, self.b, self.h = a, b, h

    def dimension(self): 
        return 2

    def perimetr(self): 
        return 2 * (self.a + self.b)

    def square(self): 
        return self.a * self.h

    def volume(self): 
        return self.square()

class Circle(Figure):
    def __init__(self, r):
        self.r = r

    def dimension(self): 
        return 2

    def perimetr(self): 
        return 2 * math.pi * self.r

    def square(self): 
        return math.pi * self.r**2

    def volume(self): 
        return self.square()

class Ball(Figure):
    def __init__(self, r):
        self.r = r

    def dimension(self): 
        return 3

    def squareSurface(self): 
        return 4 * math.pi * self.r**2

    def volume(self): 
        return (4/3) * math.pi * self.r**3

class TriangularPyramid(Triangle):
    def __init__(self, a, h):
        super().__init__(a, a, a)
        self.h = h

    def dimension(self): 
        return 3

    def squareBase(self): 
        return super().square()

    def height(self): 
        return self.h

    def volume(self): 
        return (1/3) * self.squareBase() * self.h

class QuadrangularPyramid(Rectangle):
    def __init__(self, a, b, h):
        super().__init__(a, b)
        self.h = h

    def dimension(self): 
        return 3

    def squareBase(self): 
        return super().square()

    def height(self): 
        return self.h

    def volume(self): 
        return (1/3) * self.squareBase() * self.h

class RectangularParallelepiped(Rectangle):
    def __init__(self, a, b, c):
        super().__init__(a, b)
        self.c = c

    def dimension(self): 
        return 3

    def squareBase(self): 
        return super().square()

    def height(self): 
        return self.c

    def volume(self): 
        return self.squareBase() * self.c

class Cone(Circle):
    def __init__(self, r, h):
        super().__init__(r)
        self.h = h

    def dimension(self): 
        return 3

    def squareBase(self): 
        return super().square()

    def height(self): 
        return self.h

    def volume(self): 
        return (1/3) * self.squareBase() * self.h

class TriangularPrism(Triangle):
    def __init__(self, a, b, c, h):
        super().__init__(a, b, c)
        self.h = h

    def dimension(self): 
        return 3

    def squareBase(self): 
        return super().square()

    def height(self): 
        return self.h

    def volume(self): 
        return self.squareBase() * self.h

def solve_files(file_list):
    all_figures = []
    
    mapping = {
        "Triangle": Triangle, "Rectangle": Rectangle, "Trapeze": Trapeze,
        "Parallelogram": Parallelogram, "Circle": Circle, "Ball": Ball,
        "TriangularPyramid": TriangularPyramid, "QuadrangularPyramid": QuadrangularPyramid,
        "RectangularParallelepiped": RectangularParallelepiped, "Cone": Cone,
        "TriangularPrism": TriangularPrism
    }

    for path in file_list:
        try:
            with open(path, 'r') as f:
                for line in f:
                    parts = line.split()
                    if not parts: 
                        continue
                    
                    name = parts[0]
                    args = [float(x) for x in parts[1:]]
                    
                    if name in mapping:
                        all_figures.append(mapping[name](*args))

    if all_figures:
        best = max(all_figures, key=lambda f: f.volume())
        print(f"Max measure: {best.volume():.2f}")
        print(f"Type: {type(best).__name__}")
        print(f"Dimension: {best.dimension()}")
    else:
        print("No figures found.")

if __name__ == "__main__":
    test_files = ["input01.txt", "input02.txt", "input03.txt"]
    solve_files(test_files)