from abc import ABC, abstractmethod

class PriceStrategy(ABC):
    @abstractmethod
    def calculate(self, base_price: float) -> float:
        pass


class NormalPriceStrategy(PriceStrategy):
    def calculate(self, base_price: float) -> float:
        return base_price


class DiscountPriceStrategy(PriceStrategy):
    def calculate(self, base_price: float) -> float:
        return base_price * 0.8  # 20% off


class PremiumPriceStrategy(PriceStrategy):
    def calculate(self, base_price: float) -> float:
        return base_price * 1.5  # 50% more
