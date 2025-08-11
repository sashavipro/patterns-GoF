from abc import ABC, abstractmethod

# abc product
class Button(ABC):
    @abstractmethod
    def render(self) -> None:
        pass

# concrete product
class WindowsButton(Button):
    def render(self) -> None:
        print("Рисуем кнопку в стиле Windows")

class MacOSButton(Button):
    def render(self) -> None:
        print("Рисуем кнопку в стиле Mac")

#Creator
class Dialog(ABC):
    @abstractmethod
    def create_button(self) -> Button:
        pass

    def render_window(self) -> None:
        """
        Метод, который использует фабричный метод для создания продукта,
        не зная, какой именно класс кнопки будет создан.
        """
        button = self.create_button()
        button.render()

# concrete Creator
class WindowsDialog(Dialog):
    def create_button(self) -> Button:
        return WindowsButton()

class MacOSDialog(Dialog):
    def create_button(self) -> Button:
        return MacOSButton()

if __name__ == "__main__":
    os_type = input("input (windows/macos): ").strip().lower()

    if os_type == "windows":
        dialog = WindowsDialog()
    elif os_type == "macOS":
        dialog = MacOSDialog()
    else:
        raise ValueError("unknown os")

    dialog.render_window()
