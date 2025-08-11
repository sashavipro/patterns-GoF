#general condition
class TreeType:
    def __init__(self, name, color, texture):
        self.name = name
        self.color = color
        self.texture = texture

    def draw(self, x, y):
        print(f"Рисуем {self.name} цвет {self.color} с текстурой {self.texture} в точке ({x}, {y})")

#factory flyweight
class TreeFactory:
    _tree_types = {}

    @classmethod
    def get_tree_type(cls, name, color, texture):
        key = (name, color, texture)
        if key not in cls._tree_types:
            cls._tree_types[key] = TreeType(name, color, texture)
        return cls._tree_types[key]

#External condition
class Tree:
    def __init__(self, x, y, tree_type: TreeType):
        self.x = x
        self.y = y
        self.tree_type = tree_type

    def draw(self):
        self.tree_type.draw(self.x, self.y)

if __name__ == "__main__":
    trees = []
    trees.append(Tree(10, 20, TreeFactory.get_tree_type("Дуб", "Зелёный", "Дубовая кора")))
    trees.append(Tree(30, 40, TreeFactory.get_tree_type("Дуб", "Зелёный", "Дубовая кора")))
    trees.append(Tree(50, 60, TreeFactory.get_tree_type("Берёза", "Светло-зелёный", "Берёзовая кора")))

    for tree in trees:
        tree.draw()