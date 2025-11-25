from .item import Item

class Weapon(Item):
    def __init__(self, name: str, rarity: str, base_price: float, damage: int):
        super().__init__(name, rarity, base_price)
        self.damage = damage

    def __str__(self):
        return f"{self.name} 🗡️ | DMG: {self.damage} | Rarity: {self.rarity} | Price: {self.base_price}"
