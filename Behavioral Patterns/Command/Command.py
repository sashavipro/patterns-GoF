from abc import ABC, abstractmethod

#Command interface
class Command(ABC):
    @abstractmethod
    def execute(self):
        pass

#Receiver
class Light:
    def turn_on(self):
        print("Свет включен")

    def turn_off(self):
        print("Свет выключен")

#cocrete command
class TurnOnLightCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.turn_on()

class TurnOffLightCommand(Command):
    def __init__(self, light: Light):
        self.light = light

    def execute(self):
        self.light.turn_off()

#invoker
class RemoteControl:
    def __init__(self):
        self.command = None

    def set_command(self, command: Command):
        self.command = command

    def press_button(self):
        if self.command:
            self.command.execute()

if __name__ == "__main__":
    light = Light()

    on_command = TurnOnLightCommand(light)
    off_command = TurnOffLightCommand(light)

    remote = RemoteControl()

    remote.set_command(on_command)
    remote.press_button()

    remote.set_command(off_command)
    remote.press_button()