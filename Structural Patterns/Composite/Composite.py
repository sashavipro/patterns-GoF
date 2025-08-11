from abc import ABC, abstractmethod

#Component
class FileSystemComponent(ABC):
    @abstractmethod
    def display(self, indent=0):
        pass

#Leaf
class File(FileSystemComponent):
    def __init__(self, name):
        self.name = name

    def display(self, indent=0):
        print(' ' * indent + f"Файл: {self.name}")

#compound component
class Folder(FileSystemComponent):
    def __init__(self, name):
        self.name = name
        self.children = []

    def add(self, component: FileSystemComponent):
        self.children.append(component)

    def display(self, indent=0):
        print(' ' * indent + f"Папка: {self.name}")
        for child in self.children:
            child.display(indent + 2)

if __name__ == "__main__":
    root = Folder("root")
    root.add(File("file1.txt"))
    root.add(File("file2.txt"))

    subfolder = Folder("subfolder")
    subfolder.add(File("file3.txt"))

    root.add(subfolder)

    root.display()