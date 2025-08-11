from abc import ABC, abstractmethod

class Observer(ABC):
    @abstractmethod
    def update(self, message: str):
        pass

class Subject(ABC):
    @abstractmethod
    def attach(self, observer: Observer):
        pass

    @abstractmethod
    def detach(self, observer: Observer):
        pass

    @abstractmethod
    def notify(self, message: str):
        pass

class ConcreteSubject(Subject):
    def __init__(self):
        self._observers = []

    #subscription
    def attach(self, observer: Observer):
        self._observers.append(observer)

    #unsub
    def detach(self, observer: Observer):
        self._observers.remove(observer)

    def notify(self, message: str):
        for observer in self._observers:
            observer.update(message)

class ConcreteObserverA(Observer):
    def update(self, message: str):
        print(f"[Observer A] получил сообщение: {message}")

class ConcreteObserverB(Observer):
    def update(self, message: str):
        print(f"[Observer B] получил сообщение: {message}")

if __name__ == "__main__":
    subject = ConcreteSubject()

    observer_a = ConcreteObserverA()
    observer_b = ConcreteObserverB()

    subject.attach(observer_a)
    subject.attach(observer_b)

    subject.notify("Первое событие")
    subject.detach(observer_a)
    subject.notify("Второе событие")
