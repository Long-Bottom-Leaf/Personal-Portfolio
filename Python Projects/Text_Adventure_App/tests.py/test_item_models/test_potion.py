# Potion child class

import sys
import os
import unittest

project_root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(project_root)

from models.item_models.potion import Potion

class TestPotion(unittest.TestCase):

    def test_potion_init(self):
        potion = Potion(
            name="Health Potion",
            restoration_type="health",
            restoration_value=50,
            gold_value=10
        )

        # Inherited Attributes
        self.assertEqual(potion.name, "Health Potion")
        self.assertEqual(potion.gold_value, 10)

        # Potion Attributes
        self.assertEqual(potion.restoration_type, "health")
        self.assertEqual(potion.restoration_value, 50)

    def test_potion_defaults(self):
        potion = Potion(
            name="Mana Potion",
            restoration_type=None,
            restoration_value=None,
            gold_value=0
        )

        self.assertEqual(potion.gold_value, 0)
        self.assertEqual(potion.restoration_type, None)
        self.assertEqual(potion.restoration_value, None)

    # will update test when I have the potions more fleshed out
    def test_potion_restoration_types(self):
        health = Potion(name="Health Potion", restoration_type="health", restoration_value=20)
        strength = Potion(name="Strength Potion", restoration_type="strength", restoration_value=20)
        luck = Potion(name="Luck Potion", restoration_type="luck", restoration_value=20)

        self.assertEqual(health.restoration_type, "health")
        self.assertEqual(strength.restoration_type, "strength")
        self.assertEqual(luck.restoration_type, "luck")

if __name__ == '__main__':
    unittest.main()