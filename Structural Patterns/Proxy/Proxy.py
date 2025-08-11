from abc import ABC, abstractmethod

#abc prod
class Image(ABC):
    @abstractmethod
    def display(self):
        pass

#concrete pro
class RealImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.load_from_disk()

    def load_from_disk(self):
        print(f"Загрузка {self.filename} с диска...")

    def display(self):
        print(f"Отображение {self.filename}")

#proxy
class ProxyImage(Image):
    def __init__(self, filename):
        self.filename = filename
        self.real_image = None

    def display(self):
        if self.real_image is None:
            self.real_image = RealImage(self.filename)
        self.real_image.display()

if __name__ == "__main__":
    image = ProxyImage("photo.png")

    print("first call:")
    image.display()

    print("\nsecond call:")
    image.display()