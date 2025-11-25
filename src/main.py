from colorama import Fore, Style, init
init(autoreset=True)

from patterns.item_factory import ItemFactory
from patterns.inventory_manager import InventoryManager
from patterns.price_strategy import (
    NormalPriceStrategy,
    DiscountPriceStrategy,
    PremiumPriceStrategy
)

def banner():
    print(Fore.MAGENTA + """
░█████╗░██╗███╗░░██╗██╗░░░██╗███████╗███╗░░██╗████████╗░██╗░░░░░░░██╗
██╔══██╗██║████╗░██║██║░░░██║██╔════╝████╗░██║╚══██╔══╝░██║░░██╗░░██║
███████║██║██╔██╗██║██║░░░██║█████╗░░██╔██╗██║░░░██║░░░░╚██╗████╗██╔╝
██╔══██║██║██║╚████║██║░░░██║██╔══╝░░██║╚████║░░░██║░░░░░████╔═████║░
██║░░██║██║██║░╚███║╚██████╔╝███████╗██║░╚███║░░░██║░░░░░╚██╔╝░╚██╔╝░
╚═╝░░╚═╝╚═╝╚═╝░░╚══╝░╚═════╝░╚══════╝╚═╝░░╚══╝░░░╚═╝░░░░░░╚═╝░░░╚═╝░
""")

def menu():
    print(Fore.CYAN + "\n=== INVENTORY SYSTEM (GAMER MODE) ===")
    print(Fore.YELLOW + "1 - Add Item")
    print("2 - List Items")
    print("3 - Exit\n")

def choose_strategy():
    print(Fore.GREEN + "Choose price mode:")
    print("1 - Normal")
    print("2 - Discount (20% OFF)")
    print("3 - Premium (+50%)")
    op = input("Option: ")
    
    if op == "1": return NormalPriceStrategy()
    if op == "2": return DiscountPriceStrategy()
    if op == "3": return PremiumPriceStrategy()
    return NormalPriceStrategy()

def main():
    manager = InventoryManager.get_instance()
    banner()

    while True:
        menu()
        choice = input(Fore.CYAN + "Select: ")

        if choice == "1":
            item_type = input("Item type (weapon/armor/potion): ")
            name = input("Name: ")
            rarity = input("Rarity: ")
            base_price = float(input("Base price: "))
            attribute = int(input("Damage/Defense/Heal: "))
            
            item = ItemFactory.create_item(item_type, name, rarity, base_price, attribute)
            strategy = choose_strategy()
            final_price = strategy.calculate(item.base_price)
            item.base_price = final_price

            manager.add_item(item)
            print(Fore.GREEN + f"{item.name} added to inventory!")

        elif choice == "2":
            items = manager.list_items()
            print(Fore.MAGENTA + "\n=== INVENTORY ITEMS ===")
            for i in items:
                print(Fore.WHITE + str(i))

        elif choice == "3":
            print(Fore.RED + "Exiting...")
            break

        else:
            print(Fore.RED + "Invalid option!")

if __name__ == "__main__":
    main()
