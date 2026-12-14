# Hallway Child Class

from models.world_models.room_area import Room

class Hallway(Room):
    def __init__(self, name, description, id, connected_rooms=None, npcs=None, node=None):
        super().__init__(name, description, id, npcs, node)

        self.connected_rooms = connected_rooms if connected_rooms is not None else []

    def __str__(self):
        return (
            f"Hallway: {self.name}\n"
            f"Description: {self.description}\n"
            f"Connected Rooms: {self.connected_rooms}\n"
        )