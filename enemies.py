
import random

enemies = [
    # Level 1-10
    {"name": "Goblin", "level": 1, "hp": 50, "attack": 10, "defense": 3},
    {"name": "Wolf", "level": 1, "hp": 60, "attack": 12, "defense": 4},
    {"name": "Slime", "level": 1, "hp": 40, "attack": 8, "defense": 2},
    {"name": "Zombie", "level": 5, "hp": 80, "attack": 15, "defense": 5},
    {"name": "Skeleton", "level": 5, "hp": 90, "attack": 17, "defense": 6},

    # Level 11-20
    {"name": "Orc", "level": 11, "hp": 150, "attack": 25, "defense": 10},
    {"name": "Bandit", "level": 11, "hp": 130, "attack": 28, "defense": 8},
    {"name": "Troll", "level": 15, "hp": 200, "attack": 30, "defense": 15},
    {"name": "Dark Archer", "level": 15, "hp": 160, "attack": 35, "defense": 9},
    {"name": "Giant Spider", "level": 18, "hp": 180, "attack": 32, "defense": 12},

    # Level 21-30
    {"name": "Vampire", "level": 21, "hp": 300, "attack": 45, "defense": 20},
    {"name": "Werewolf", "level": 21, "hp": 320, "attack": 50, "defense": 18},
    {"name": "Necromancer", "level": 25, "hp": 280, "attack": 55, "defense": 15},
    {"name": "Ice Golem", "level": 25, "hp": 400, "attack": 48, "defense": 30},
    {"name": "Fire Demon", "level": 28, "hp": 380, "attack": 60, "defense": 22},

    # Level 31-50
    {"name": "Sand Warrior", "level": 31, "hp": 450, "attack": 65, "defense": 30},
    {"name": "Ancient Guardian", "level": 31, "hp": 500, "attack": 60, "defense": 40},
    {"name": "Dark Knight", "level": 40, "hp": 600, "attack": 75, "defense": 45},
    {"name": "Stone Dragon", "level": 40, "hp": 700, "attack": 80, "defense": 50},
    {"name": "Shadow Beast", "level": 45, "hp": 650, "attack": 85, "defense": 40},

    # Level 51-100
    {"name": "Lava Monster", "level": 51, "hp": 800, "attack": 100, "defense": 55},
    {"name": "Frost Titan", "level": 60, "hp": 1000, "attack": 110, "defense": 65},
    {"name": "Sky Dragon", "level": 70, "hp": 1200, "attack": 125, "defense": 75},
    {"name": "Demon Warrior", "level": 80, "hp": 1500, "attack": 140, "defense": 85},
    {"name": "Dark Lord", "level": 90, "hp": 1800, "attack": 160, "defense": 100}
]


def get_enemy(player_level):

    available = [
        enemy for enemy in enemies
        if enemy["level"] <= player_level
    ]

    if not available:
        available = enemies[:5]

    enemy = random.choice(available).copy()

    difference = player_level - enemy["level"]
    multiplier = 1 + (difference * 0.08)

    enemy["hp"] = int(enemy["hp"] * multiplier)
    enemy["attack"] = int(enemy["attack"] * multiplier)
    enemy["defense"] = int(enemy["defense"] * multiplier)

    enemy["max_hp"] = enemy["hp"]

    return enemy


def show_enemies():

    print("\n========== ENEMY LIST ==========")

    for enemy in enemies:
        print(
            enemy["name"],
            "| Level:", enemy["level"],
            "| HP:", enemy["hp"],
            "| Attack:", enemy["attack"],
            "| Defense:", enemy["defense"]
        )


if __name__ == "__main__":
    show_enemies()

    print("\nRandom Enemy Test:")
    print(get_enemy(10))
