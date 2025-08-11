from abc import ABC, abstractmethod

#abc product
class Button(ABC):
    @abstractmethod
    def render(self):
        pass

class Checkbox(ABC):
    @abstractmethod
    def render(self):
        pass

#concrete product
class WindowsButton(Button):
    def render(self):
        print("Рисуем кнопку в стиле Windows")

class MacButton(Button):
    def render(self):
        print("Рисуем кнопку в стиле Mac")

class WindowsCheckbox(Checkbox):
    def render(self):
        print("Рисуем флажок в стиле Windows")

class MacCheckbox(Checkbox):
    def render(self):
        print("Рисуем флажок в стиле Mac")

#abc factory
class GUIFactory(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    @abstractmethod
    def create_checkbox(self) -> Checkbox:
        pass

#fab for concrete OS
class WindowsFactory(GUIFactory):
    def create_button(self) -> Button:
        return WindowsButton()

    def create_checkbox(self) -> Checkbox:
        return WindowsCheckbox()

class MacFactory(GUIFactory):
    def create_button(self) -> Button:
        return MacButton()

    def create_checkbox(self) -> Checkbox:
        return MacCheckbox()

def render_ui(factory: GUIFactory):
    button = factory.create_button()
    checkbox = factory.create_checkbox()
    button.render()
    checkbox.render()

if __name__ == "__main__":
    os_type = input("Введите тип операционной системы (Win/Mac): ").strip()

    if os_type.lower() == "windows":
        factory = WindowsFactory()
    elif os_type.lower() == "mac":
        factory = MacFactory()
    else:
        print("Неизвестная ОС. Используется фабрика по умолчанию (Win).")
        factory = WindowsFactory()

    render_ui(factory)