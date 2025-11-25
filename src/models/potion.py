from .item import Item

class Potion(Item):
    def __init__(self, name: str, rarity: str, base_price: float, heal_amount: int):
        super().__init__(name, rarity, base_price)
        self.heal_amount = heal_amount

    def __str__(self):
        return f"{self.name} 🧪 | HEAL: {self.heal_amount} | Rarity: {self.rarity} | Price: {self.base_price}"
