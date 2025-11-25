from .item import Item

class Armor(Item):
    def __init__(self, name: str, rarity: str, base_price: float, defense: int):
        super().__init__(name, rarity, base_price)
        self.defense = defense

    def __str__(self):
        return f"{self.name} 🛡️ | DEF: {self.defense} | Rarity: {self.rarity} | Price: {self.base_price}"
