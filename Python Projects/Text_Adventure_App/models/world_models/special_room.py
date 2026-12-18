# Child of room_area
# Special room structure

from models.world_models.room_area import Room

class SpecialRoom(Room):
    def __init__(self, name, description, id, npcs=None, interaction_type=None, is_completed=False, node=None):
        super().__init__(name, description, id, npcs, node)

        self.interaction_type = interaction_type
        self.is_completed = is_completed