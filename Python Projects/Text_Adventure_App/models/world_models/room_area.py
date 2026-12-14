# Room child class

# need to be updated with items once world services and navigation is created

from models.world_models.area_parent import Area

class Room(Area):
    def __init__(self, name, description, id, npcs=None, node=None):
        super().__init__(name, description, id, node)

        self.npcs = npcs if npcs is not None else []

    def add_npc(self, npc_identifier):
        if npc_identifier not in self.npcs:
            self.npcs.append(npc_identifier)
        else:
            pass # will update with error handling later

    def remove_npc(self, npc_identifier):
        if npc_identifier in self.npcs:
            self.npcs.remove(npc_identifier)
        else:
            pass # will update

    def update_npc(self, new_npc_identifier, old_npc_identifier):
        if old_npc_identifier in self.npcs:
            index = self.npcs.index(old_npc_identifier)
            self.npcs[index] = new_npc_identifier
        else:
            pass # will update

    def get_npc(self, npc_identifier):
        for identifier in self.npcs:
            if identifier == npc_identifier:
                return npc_identifier
            else:
                pass # will update
        return None

    def __str__(self):
        return (
            f"Room: {self.name}\n"
            f"{self.description}\n"
        )