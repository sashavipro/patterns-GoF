import copy
from abc import ABC, abstractmethod

#abc prod
class Prototype(ABC):
    @abstractmethod
    def clone(self):
        pass

# concrete prod
class Car(Prototype):
    def __init__(self, model, color, options):
        self.model = model
        self.color = color
        self.options = options

    def clone(self):
        return copy.deepcopy(self)

    def __str__(self):
        return f"Car(model={self.model}, color={self.color}, options={self.options})"

if __name__ == "__main__":
    original_car = Car("Tesla Model S", "Red", ["Autopilot", "Panoramic roof"])
    print("Original:", original_car)

    cloned_car = original_car.clone()
    print("Cloned:", cloned_car)

    cloned_car.color = "Black"
    cloned_car.options.append("Spoiler")

    print("\nAfter modification:")
    print("Original:", original_car)
    print("Cloned:", cloned_car)
