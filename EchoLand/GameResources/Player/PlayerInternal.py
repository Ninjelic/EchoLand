import Gameplay.Adventure.AdventureInternal as AD
import GameResources.Spirits.SpiritInternal as SI
import GameResources.Spirits.SpiritIndex as SIn

class Player:
    def __init__(self, name):
        self.name = name
        self.equipped = {
            "attacks": {
                "1": "None",
                "2": "None",
                "3": "None",
                "4": "None"
            },
            "gem": "None",
            "spirit": "None"
        }
        self.inventory = {
            "spirits": [],
            "gems": [],
            "attacks": [],
            "materials": [],
            "weapons": []
        }
        self.enemy = "None"

    def equip(self, equipment):
        pass

    def encounter(self):
        self.enemy = {
            "Name": AD.adventure().get("Name", "None"),
            "Damage": AD.adventure().get("Damage", "None"),
            "Drops": AD.adventure().get("Drops", "None"),
        }
        print(self.enemy.get("Name", "None"))
        print(self.enemy.get("Damage", "None"))
        input("Fight? Run? Bag? Spirits?\n")

    def open_inv(self, category):
        print(*self.inventory.get(category, "Unknown inventory category"))

    def acquire(self, item):
        self.inventory[item["invslot"]].append(item["Name"])

    def init_attack(self):
        pass