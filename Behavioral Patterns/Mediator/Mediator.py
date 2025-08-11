from abc import ABC, abstractmethod

class Mediator(ABC):
    @abstractmethod
    def send_message(self, message: str, sender: "Colleague"):
        pass

#concrete Mediator
class ChatMediator(Mediator):
    def __init__(self):
        self.users = []

    def add_user(self, user: "Colleague"):
        self.users.append(user)

    def send_message(self, message: str, sender: "Colleague"):
        for user in self.users:
            if user != sender:
                user.receive(message)

#user Interface
class Colleague(ABC):
    def __init__(self, mediator: Mediator, name: str):
        self.mediator = mediator
        self.name = name

    @abstractmethod
    def send(self, message: str):
        pass

    @abstractmethod
    def receive(self, message: str):
        pass

#concrete user
class User(Colleague):
    def send(self, message: str):
        print(f"{self.name} отправляет сообщение: {message}")
        self.mediator.send_message(message, self)

    def receive(self, message: str):
        print(f"{self.name} получил сообщение: {message}")

if __name__ == "__main__":
    chat = ChatMediator()

    user1 = User(chat, "Алиса")
    user2 = User(chat, "Боб")
    user3 = User(chat, "Ева")

    chat.add_user(user1)
    chat.add_user(user2)
    chat.add_user(user3)

    user1.send("Привет всем!")
    user3.send("Всем хорошего дня!")