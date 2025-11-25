class Item:
    def __init__(self, name: str, rarity: str, base_price: float):
        self.name = name
        self.rarity = rarity
        self.base_price = base_price

    def __str__(self):
        return f"{self.name} | Rarity: {self.rarity} | Price: {self.base_price}"
