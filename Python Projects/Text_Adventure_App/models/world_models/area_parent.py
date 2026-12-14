# Area Parent Class

class Area:
    def __init__(self, name, description, id, node=None):
        self.name = name
        self.description = description
        self.id = id
        self.node = node

    def __str__(self):
        return (
            f"Name: {self.name}\n"
            f"Description: {self.description}\n"
        )