# Hallway Child Class

# needs updating

from models.world_models.floor_area import FloorArea

class Hallway(FloorArea):
    def __init__(self, name, description, areas=None, connected_rooms=None, node=None):
        super().__init__(name, description, areas, node)

        self.connected_rooms = connected_rooms if connected_rooms is not None else []

    def add_hallway(self, hallway, areas):
        if hallway not in self.areas:
            self.areas.append(hallway)
        else:
            pass # will update with error handling later

    def remove_hallway(self, hallway):
        if hallway in self.areas:
            self.areas.remove(hallway)
        else:
            pass # will update with error handling later

    def update_hallway(self, old_hallway, new_hallway):
        if old_hallway in self.hallways:
            index = self.hallways.index(old_hallway)
            self.areas[index] = new_hallway

    def get_hallway(self, hallway_name):
        for hallway in self.hallways:
            if hallway.name == hallway_name:
                return hallway
            else:
                pass # will update with error handling later

    def __str__(self):
        return(
            f"Hallway: {self.name}\n"
            f"{self.description}\n"
            f"Connected Rooms: {self.connected_rooms}"
        )