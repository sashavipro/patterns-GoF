from abc import ABC, abstractmethod

#abc prod
class Text(ABC):
    @abstractmethod
    def render(self) -> str:
        pass

 #concrete prod
class PlainText(Text):
    def __init__(self, content: str):
        self.content = content

    def render(self) -> str:
        return self.content

#decorator
class TextDecorator(Text):
    def __init__(self, wrapped: Text):
        self.wrapped = wrapped

#concrete decorator
class BoldDecorator(TextDecorator):
    def render(self) -> str:
        return f"<b>{self.wrapped.render()}</b>"

class ItalicDecorator(TextDecorator):
    def render(self) -> str:
        return f"<i>{self.wrapped.render()}</i>"

if __name__ == "__main__":
    text = PlainText("Привет")

    decorated = BoldDecorator(ItalicDecorator(text))

    print(decorated.render())