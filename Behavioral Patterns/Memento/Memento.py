from abc import ABC, abstractmethod
from datetime import datetime

#abc prod
class Memento(ABC):
    @abstractmethod
    def get_state(self):
        pass

    @abstractmethod
    def get_date(self):
        pass

#concrete prod
class ConcreteMemento(Memento):
    def __init__(self, state):
        self._state = state
        self._date = datetime.now()

    def get_state(self):
        return self._state

    def get_date(self):
        return self._date

#Originator
class Editor:
    def __init__(self):
        self._text = ""

    def type(self, words):
        self._text += words

    def save(self) -> Memento:
        return ConcreteMemento(self._text)

    def restore(self, memento: Memento):
        self._text = memento.get_state()

    def get_text(self):
        return self._text

#Caretaker
class History:
    def __init__(self):
        self._mementos = []

    def push(self, memento: Memento):
        self._mementos.append(memento)

    def pop(self) -> Memento:
        return self._mementos.pop() if self._mementos else None


if __name__ == "__main__":
    editor = Editor()
    history = History()

    editor.type("Привет, ")
    editor.type("мир!")
    history.push(editor.save())  # сохраняем состояние

    editor.type(" Это лишний текст.")
    print(f"[Текущий текст]: {editor.get_text()}")

    memento = history.pop()
    if memento:
        print(f"[Откат к]: {memento.get_date()} — {memento.get_state()}")
        editor.restore(memento)

    print(f"[После Undo]: {editor.get_text()}")