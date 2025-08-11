from abc import ABC, abstractmethod

class State(ABC):
    @abstractmethod
    def handle(self, context):
        pass

class ConcreteStateA(State):
    def handle(self, context):
        print("Состояние A: выполняю действие и перехожу в B")
        context.set_state(ConcreteStateB())

class ConcreteStateB(State):
    def handle(self, context):
        print("Состояние B: выполняю действие и перехожу в A")
        context.set_state(ConcreteStateA())

class Context:
    def __init__(self, state: State):
        self._state = state

    def set_state(self, state: State):
        self._state = state

    def request(self):
        self._state.handle(self)

if __name__ == "__main__":
    context = Context(ConcreteStateA())

    context.request()  # A to B
    context.request()  # B to A
    context.request()  # A to B