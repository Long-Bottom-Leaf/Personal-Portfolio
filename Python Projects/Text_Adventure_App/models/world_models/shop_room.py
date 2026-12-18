# Child of room_area
# Shop room structure

from models.world_models.room_area import Room

class ShopRoom(Room):
    def __init__(self, name, description, id, npc_identifier, npcs=None, interaction_type="Shop", is_completed=False, node=None):
        super().__init__(name, description, id, npcs, node)

        self.npc_identifier = npc_identifier
        self.interaction_type = interaction_type
        self.is_completed = is_completed