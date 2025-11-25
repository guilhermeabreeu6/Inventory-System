from models.weapon import Weapon
from models.armor import Armor
from models.potion import Potion


class ItemFactory:
    @staticmethod
    def create_item(item_type: str, name: str, rarity: str, base_price: float, attribute: int):
        item_type = item_type.lower()

        if item_type == "weapon":
            return Weapon(name, rarity, base_price, attribute)
        elif item_type == "armor":
            return Armor(name, rarity, base_price, attribute)
        elif item_type == "potion":
            return Potion(name, rarity, base_price, attribute)
        else:
            raise ValueError("Invalid item type!")
