class InventoryManager:
    _instance = None

    def __init__(self):
        if InventoryManager._instance is not None:
            raise Exception("Use get_instance()")
        self.items = []

    @staticmethod
    def get_instance():
        if InventoryManager._instance is None:
            InventoryManager._instance = InventoryManager()
        return InventoryManager._instance

    def add_item(self, item):
        self.items.append(item)

    def list_items(self):
        return self.items
