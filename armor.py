
armors = [
    {"name": "Wooden Armor", "rank": "Common", "defense": 5, "hp": 20, "mana": 5, "crit_resistance": 1, "price": 100, "level": 1},
    {"name": "Leather Armor", "rank": "Common", "defense": 8, "hp": 30, "mana": 5, "crit_resistance": 2, "price": 150, "level": 1},

    {"name": "Iron Armor", "rank": "Rare", "defense": 15, "hp": 50, "mana": 10, "crit_resistance": 3, "price": 300, "level": 10},
    {"name": "Steel Armor", "rank": "Rare", "defense": 20, "hp": 60, "mana": 15, "crit_resistance": 4, "price": 400, "level": 10},

    {"name": "Crystal Armor", "rank": "Super Rare", "defense": 30, "hp": 100, "mana": 30, "crit_resistance": 6, "price": 700, "level": 20},
    {"name": "Shadow Armor", "rank": "Super Rare", "defense": 35, "hp": 90, "mana": 40, "crit_resistance": 7, "price": 800, "level": 20},

    {"name": "Flame Armor", "rank": "Epic", "defense": 50, "hp": 150, "mana": 50, "crit_resistance": 10, "price": 1200, "level": 30},
    {"name": "Ice Armor", "rank": "Epic", "defense": 55, "hp": 140, "mana": 60, "crit_resistance": 12, "price": 1300, "level": 30},

    {"name": "Phoenix Armor", "rank": "Mythical", "defense": 75, "hp": 250, "mana": 100, "crit_resistance": 15, "price": 2500, "level": 50},
    {"name": "Demon Armor", "rank": "Mythical", "defense": 85, "hp": 280, "mana": 90, "crit_resistance": 18, "price": 2800, "level": 50},

    {"name": "Dragon Armor", "rank": "Legendary", "defense": 120, "hp": 400, "mana": 150, "crit_resistance": 25, "price": 5000, "level": 70},
    {"name": "God Armor", "rank": "Legendary", "defense": 150, "hp": 500, "mana": 200, "crit_resistance": 30, "price": 6000, "level": 80}
]


def show_armors():
    print("\n========== ARMOR SHOP ==========")

    for armor in armors:
        print("\nName:", armor["name"])
        print("Rank:", armor["rank"])
        print("Defense:", armor["defense"])
        print("HP Bonus:", armor["hp"])
        print("Mana Bonus:", armor["mana"])
        print("Critical Resistance:", armor["crit_resistance"])
        print("Price:", armor["price"])
        print("Required Level:", armor["level"])


if __name__ == "__main__":
    show_armors()
