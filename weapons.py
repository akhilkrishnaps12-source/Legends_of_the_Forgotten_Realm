
weapons = [
    {"name": "Wooden Sword", "rank": "Common", "damage": 10, "critical_bonus": 0, "price": 50, "level": 1},
    {"name": "Rusty Axe", "rank": "Common", "damage": 12, "critical_bonus": 0, "price": 60, "level": 1},
    {"name": "Training Bow", "rank": "Common", "damage": 11, "critical_bonus": 0, "price": 55, "level": 1},

    {"name": "Iron Sword", "rank": "Uncommon", "damage": 20, "critical_bonus": 2, "price": 150, "level": 5},
    {"name": "Steel Axe", "rank": "Uncommon", "damage": 23, "critical_bonus": 2, "price": 180, "level": 5},
    {"name": "Hunter Bow", "rank": "Uncommon", "damage": 21, "critical_bonus": 2, "price": 170, "level": 5},

    {"name": "Crystal Blade", "rank": "Rare", "damage": 35, "critical_bonus": 5, "price": 350, "level": 10},
    {"name": "Shadow Dagger", "rank": "Rare", "damage": 38, "critical_bonus": 5, "price": 400, "level": 10},
    {"name": "Lightning Bow", "rank": "Rare", "damage": 36, "critical_bonus": 5, "price": 380, "level": 10},

    {"name": "Flame Sword", "rank": "Super Rare", "damage": 50, "critical_bonus": 8, "price": 700, "level": 20},
    {"name": "Ice Spear", "rank": "Super Rare", "damage": 55, "critical_bonus": 8, "price": 750, "level": 20},
    {"name": "Thunder Hammer", "rank": "Super Rare", "damage": 58, "critical_bonus": 8, "price": 800, "level": 20},

    {"name": "Phoenix Blade", "rank": "Epic", "damage": 75, "critical_bonus": 12, "price": 1200, "level": 30},
    {"name": "Demon Slayer", "rank": "Epic", "damage": 80, "critical_bonus": 12, "price": 1300, "level": 30},
    {"name": "Celestial Staff", "rank": "Epic", "damage": 78, "critical_bonus": 12, "price": 1250, "level": 30},

    {"name": "Dragon Claw", "rank": "Mythical", "damage": 110, "critical_bonus": 18, "price": 2500, "level": 50},
    {"name": "Dark Reaper", "rank": "Mythical", "damage": 120, "critical_bonus": 18, "price": 2800, "level": 50},
    {"name": "Soul Destroyer", "rank": "Mythical", "damage": 115, "critical_bonus": 18, "price": 2700, "level": 50},

    {"name": "Dragon King's Sword", "rank": "Legendary", "damage": 160, "critical_bonus": 25, "price": 5000, "level": 70},
    {"name": "Blade of Eternity", "rank": "Legendary", "damage": 180, "critical_bonus": 25, "price": 6000, "level": 80},
    {"name": "Bow of the Gods", "rank": "Legendary", "damage": 175, "critical_bonus": 25, "price": 5500, "level": 80}
]


def show_weapons():
    print("\n========== WEAPON SHOP ==========")

    for weapon in weapons:
        print("\nName:", weapon["name"])
        print("Rank:", weapon["rank"])
        print("Damage:", weapon["damage"])
        print("Critical Bonus:", weapon["critical_bonus"])
        print("Price:", weapon["price"])
        print("Required Level:", weapon["level"])


if __name__ == "__main__":
    show_weapons()
