# Area parent test

import sys
import os
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)

from models.world_models.area_parent import Area

class TestArea(unittest.TestCase):

    def test_area_init(self):
        area = Area(
            name="Starting Hallway",
            description="The starting hallway.",
            id="F1-H1", #temp id structure, Floor 1-Hallway 1
            node=1
        )

        self.assertEqual(area.name, "Starting Hallway")
        self.assertEqual(area.description, "The starting hallway.")
        self.assertEqual(area.id, "F1-H1")
        self.assertEqual(area.node, 1)

    def test_area_default_node(self):
        area = Area(
            name="Starting Hallway",
            description="The starting hallway.",
            id="F1-H1"
        )

        self.assertIsNone(area.node)

    def test_area_str(self):
        area = Area(
            name="Starting Hallway",
            description="The starting hallway.",
            id="F1-H1", #temp id structure, Floor 1-Hallway 1
            node=1
        )

        expected = (
            "Name: Starting Hallway\n"
            "Description: The starting hallway.\n"
        )

        self.assertEqual(str(area), expected)

if __name__ == '__main__':
    unittest.main()