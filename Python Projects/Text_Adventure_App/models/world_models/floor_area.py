# Area Parent Class
# An entire floor

from models.world_models.area_parent import Area

class FloorArea(Area):
    def __init__(self, name, description, areas=None, node=None):
        super().__init__(name, description, node)

        self.areas = areas if areas is not None else []

    def add_area(self, area):
        if area not in self.areas:
            self.areas.append(area)
        else:
            pass # will update with error handling later

    def remove_area(self, area):
        if area in self.areas:
            self.areas.remove(area)
        else:
            pass # will update with error handling later

    def update_area(self, old_area, new_area):
        if old_area in self.areas:
            index = self.areas.index(old_area)
            self.areas[index] = new_area
        else:
            pass # will update with error handling later

    def get_area(self, area_name):
        for area in self.areas:
            if area.name == area_name:
                return area
        return None

    def __str__(self):
        return (
            f"Floor: {self.name}\n"
            f"Description: {self.description}\n"
            f"Areas: {[area.name for area in self.areas]}\n"
        )
