# Child of room_area
# Combat room structure

from models.world_models.room_area import Room

class Battle_Room(Room):
    def __init__(self, name, description, id, enemy_identifiers=None, npcs=None, encounter_type="Basic", is_cleared=False, node=None):
        super().__init__(name, description, id, npcs, node)

        self.enemy_identifiers = enemy_identifiers if enemy_identifiers is not None else []
        self.encounter_type = encounter_type
        self.is_cleared = is_cleared