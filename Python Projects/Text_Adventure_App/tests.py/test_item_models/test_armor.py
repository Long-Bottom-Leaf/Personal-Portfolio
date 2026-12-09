# Armor child class

import sys
import os
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)

from models.item_models.armor import Armor

class TestArmor(unittest.TestCase):

    def test_armor_init(self):
        armor = Armor(
            name="Leather Armor",
            armor_value=0,
            gold_value=5,
            is_equipped=False
        )

        # Inherited Attributes
        self.assertEqual(armor.name, "Leather Armor")
        self.assertEqual(armor.gold_value, 5)
        self.assertEqual(armor.is_equipped, False)

        # Armor Attributes
        self.assertEqual(armor.armor_value, 0)

    def test_armor_defaults(self):
        armor = Armor(name="Basic Armor")

        self.assertEqual(armor.armor_value, 0)
        self.assertEqual(armor.gold_value, 0)
        self.assertFalse(armor.is_equipped)

    def test_armor_equipped(self):
        armor = Armor(
            name="Leather Armor",
            is_equipped=True
        )

        self.assertTrue(armor.is_equipped)

if __name__ == '__main__':
    unittest.main()