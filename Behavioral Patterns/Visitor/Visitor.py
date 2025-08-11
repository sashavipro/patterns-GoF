from abc import ABC, abstractmethod

class Element(ABC):
    @abstractmethod
    def accept(self, visitor):
        pass

class ConcreteElementA(Element):
    def accept(self, visitor):
        visitor.visit_concrete_element_a(self)

    def operation_a(self):
        return "Данные A"

class ConcreteElementB(Element):
    def accept(self, visitor):
        visitor.visit_concrete_element_b(self)

    def operation_b(self):
        return "Данные B"

class Visitor(ABC):
    @abstractmethod
    def visit_concrete_element_a(self, element: ConcreteElementA):
        pass

    @abstractmethod
    def visit_concrete_element_b(self, element: ConcreteElementB):
        pass

class ConcreteVisitor1(Visitor):
    def visit_concrete_element_a(self, element: ConcreteElementA):
        print(f"{element.operation_a()} обработаны Visitor1")

    def visit_concrete_element_b(self, element: ConcreteElementB):
        print(f"{element.operation_b()} обработаны Visitor1")

class ConcreteVisitor2(Visitor):
    def visit_concrete_element_a(self, element: ConcreteElementA):
        print(f"{element.operation_a()} обработаны Visitor2")

    def visit_concrete_element_b(self, element: ConcreteElementB):
        print(f"{element.operation_b()} обработаны Visitor2")

if __name__ == "__main__":
    elements = [ConcreteElementA(), ConcreteElementB()]

    visitor1 = ConcreteVisitor1()
    visitor2 = ConcreteVisitor2()

    print("=== Visitor1 ===")
    for elem in elements:
        elem.accept(visitor1)

    print("\n=== Visitor2 ===")
    for elem in elements:
        elem.accept(visitor2)
