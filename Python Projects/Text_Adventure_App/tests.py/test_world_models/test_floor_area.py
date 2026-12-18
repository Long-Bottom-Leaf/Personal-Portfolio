# Area parent test

import sys
import os
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)

from models.world_models.floor_area import FloorArea

class TestFloorArea(unittest.TestCase):

    def test_FA_init(self):
        floor_area = FloorArea(
            name="First Floor",
            description="Main floor of dungeon.",
            id="F1-H1",
            areas=[],
            node=2
        )

        self.assertEqual(floor_area.name, "First Floor")
        self.assertEqual(floor_area.description, "Main floor of dungeon.")
        self.assertEqual(floor_area.id, "F1-H1")
        self.assertEqual(floor_area.areas, [])
        self.assertEqual(floor_area.node, 2)

if __name__ == '__main__':
    unittest.main()