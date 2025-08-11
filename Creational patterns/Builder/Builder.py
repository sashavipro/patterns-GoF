from abc import ABC, abstractmethod

#abc product
class Computer:
    def __init__(self):
        self.cpu = None
        self.gpu = None
        self.ram = None

    def __str__(self):
        return f"PC with CPU: {self.cpu}, GPU: {self.gpu}, RAM: {self.ram}"

#abc builder
class ComputerBuilder(ABC):
    @abstractmethod
    def set_cpu(self):
        pass

    @abstractmethod
    def set_gpu(self):
        pass

    @abstractmethod
    def set_ram(self):
        pass

    @abstractmethod
    def get_result(self) -> Computer:
        pass

#concrete builder for PC
class GamingComputerBuilder(ComputerBuilder):
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self):
        self.computer.cpu = "Ryzen 7 9800x3d"

    def set_gpu(self):
        self.computer.gpu = "RTX 4090"

    def set_ram(self):
        self.computer.ram = "64GB DDR5"

    def get_result(self) -> Computer:
        return self.computer

class OfficeComputerBuilder(ComputerBuilder):
    def __init__(self):
        self.computer = Computer()

    def set_cpu(self):
        self.computer.cpu = "Intel Core i5"

    def set_gpu(self):
        self.computer.gpu = "Integrated Graphics"

    def set_ram(self):
        self.computer.ram = "16GB DDR4"

    def get_result(self) -> Computer:
        return self.computer

#Director
class Director:
    def __init__(self, builder: ComputerBuilder):
        self._builder = builder

    def construct_computer(self):
        self._builder.set_cpu()
        self._builder.set_gpu()
        self._builder.set_ram()

if __name__ == "__main__":
    gaming_builder = GamingComputerBuilder()
    director = Director(gaming_builder)
    director.construct_computer()
    gaming_pc = gaming_builder.get_result()
    print("Gaming PC:", gaming_pc)

    office_builder = OfficeComputerBuilder()
    director = Director(office_builder)
    director.construct_computer()
    office_pc = office_builder.get_result()
    print("Office PC:", office_pc)