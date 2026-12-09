# Room child class

from models.world_models.area_parent import Area

class Room(Area):
    def __init__(self, name, description, npcs=None, node=None):
        super().__init__(name, description, node)

        self.npcs = npcs if npcs is not None else []

    def add_room(self, room):
        if room not in self.rooms:
            self.areas.append(room)
        else:
            pass # will update with error handling later

    def remote_room(self, room):
        if room in self.rooms:
            self.rooms.romove(room)
        else:
            pass # will update with error handling later

    def update_room(self, old_room, new_room):
        if old_room in self.rooms:
            index = self.index(old_room)
            self.rooms[index] = new_room
        else:
            pass # will update with error handling later

    def get_room(self, room_name):
        for room in self.rooms:
            if room.name == room_name:
                return room
        return None

    def __str__(self):
        return (
            f"Room: {self.name}"
            f"{self.description}"
            f"A {self.npcs} is facing you!"
        )