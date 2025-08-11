from abc import ABC, abstractmethod

class AbstractClass(ABC):

    def template_method(self):
        self.base_operation1()
        self.required_operations1()
        self.base_operation2()
        self.required_operations2()
        self.base_operation3()

    def base_operation1(self):
        print("Базовая операция 1")

    def base_operation2(self):
        print("Базовая операция 2")

    def base_operation3(self):
        print("Базовая операция 3")

    @abstractmethod
    def required_operations1(self):
        pass

    @abstractmethod
    def required_operations2(self):
        pass


class ConcreteClassA(AbstractClass):
    def required_operations1(self):
        print("Конкретная операция A1")

    def required_operations2(self):
        print("Конкретная операция A2")


class ConcreteClassB(AbstractClass):
    def required_operations1(self):
        print("Конкретная операция B1")

    def required_operations2(self):
        print("Конкретная операция B2")

if __name__ == "__main__":
    print("Выполнение алгоритма для A:")
    ConcreteClassA().template_method()

    print("\nВыполнение алгоритма для B:")
    ConcreteClassB().template_method()
