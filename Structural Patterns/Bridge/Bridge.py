from abc import ABC, abstractmethod

#bridge
class Renderer(ABC):
    @abstractmethod
    def render_circle(self, radius):
        pass

#concrete prod
class VectorRenderer(Renderer):
    def render_circle(self, radius):
        print(f"Рисуем круг векторной графикой с радиусом {radius}")

class RasterRenderer(Renderer):
    def render_circle(self, radius):
        print(f"Рисуем круг растрово с радиусом {radius}")

#abc prod
class Shape(ABC):
    def __init__(self, renderer: Renderer):
        self.renderer = renderer

    @abstractmethod
    def draw(self):
        pass

#concrete prod
class Circle(Shape):
    def __init__(self, renderer: Renderer, radius: float):
        super().__init__(renderer)
        self.radius = radius

    def draw(self):
        self.renderer.render_circle(self.radius)

if __name__ == "__main__":
    vector = VectorRenderer()
    raster = RasterRenderer()

    circle1 = Circle(vector, 5)
    circle2 = Circle(raster, 10)

    circle1.draw()
    circle2.draw()