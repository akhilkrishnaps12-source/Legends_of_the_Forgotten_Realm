
potions = [
    {"name": "Small Health Potion", "type": "Health", "value": 30, "price": 50},
    {"name": "Medium Health Potion", "type": "Health", "value": 60, "price": 100},
    {"name": "Large Health Potion", "type": "Health", "value": 100, "price": 200},

    {"name": "Small Mana Potion", "type": "Mana", "value": 30, "price": 50},
    {"name": "Medium Mana Potion", "type": "Mana", "value": 60, "price": 100},
    {"name": "Large Mana Potion", "type": "Mana", "value": 100, "price": 200},

    {"name": "Strength Potion", "type": "Attack", "value": 20, "price": 150},
    {"name": "Super Strength Potion", "type": "Attack", "value": 40, "price": 300},

    {"name": "Defense Potion", "type": "Defense", "value": 20, "price": 150},
    {"name": "Super Defense Potion", "type": "Defense", "value": 40, "price": 300},

    {"name": "Critical Potion", "type": "Critical", "value": 10, "price": 200},
    {"name": "Speed Potion", "type": "Speed", "value": 15, "price": 150},

    {"name": "Full Recovery Potion", "type": "Recovery", "value": 100, "price": 500},
    {"name": "Antidote Potion", "type": "Poison", "value": 100, "price": 100},
    {"name": "Immortality Potion", "type": "Special", "value": 1, "price": 1000}
]


def show_potions():
    print("\n========== POTION SHOP ==========")

    for potion in potions:
        print("\nName:", potion["name"])
        print("Type:", potion["type"])
        print("Value:", potion["value"])
        print("Price:", potion["price"])


if __name__ == "__main__":
    show_potions()
