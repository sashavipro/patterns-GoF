from abc import ABC, abstractmethod

#handler
class Handler(ABC):
    def __init__(self):
        self._next_handler = None

    def set_next(self, handler):
        self._next_handler = handler
        return handler  # для цепочки вызовов

    @abstractmethod
    def handle(self, request):
        if self._next_handler:
            return self._next_handler.handle(request)
        return None

#concrete handler
class SupportHandler(Handler):
    def handle(self, request):
        if request == "техническая проблема":
            return "Поддержка решила проблему"
        return super().handle(request)

class ManagerHandler(Handler):
    def handle(self, request):
        if request == "жалоба":
            return "Менеджер обработал жалобу"
        return super().handle(request)

class DirectorHandler(Handler):
    def handle(self, request):
        if request == "возврат денег":
            return "Директор одобрил возврат"
        return super().handle(request)

if __name__ == "__main__":
    support = SupportHandler()
    manager = ManagerHandler()
    director = DirectorHandler()

    support.set_next(manager).set_next(director)

    requests = ["техническая проблема", "жалоба", "возврат денег", "неизвестно"]

    for r in requests:
        result = support.handle(r)
        if result:
            print(f"{r} → {result}")
        else:
            print(f"{r} → никто не смог обработать")