
import random

skills = {
    "Warrior": [
        {"name": "Slash", "mana": 10, "power": 1.5},
        {"name": "Shield Bash", "mana": 15, "power": 1.8},
        {"name": "Rage", "mana": 25, "power": 2.2},
        {"name": "Earthquake", "mana": 40, "power": 3.0}
    ],

    "Mage": [
        {"name": "Fireball", "mana": 15, "power": 1.8},
        {"name": "Ice Blast", "mana": 25, "power": 2.2},
        {"name": "Thunder Strike", "mana": 35, "power": 2.8},
        {"name": "Meteor", "mana": 50, "power": 3.5}
    ],

    "Archer": [
        {"name": "Multi Shot", "mana": 10, "power": 1.5},
        {"name": "Poison Arrow", "mana": 20, "power": 2.0},
        {"name": "Explosive Arrow", "mana": 35, "power": 2.8},
        {"name": "Sniper Shot", "mana": 45, "power": 3.5}
    ],

    "Assassin": [
        {"name": "Backstab", "mana": 10, "power": 1.8},
        {"name": "Smoke Bomb", "mana": 20, "power": 2.0},
        {"name": "Shadow Strike", "mana": 35, "power": 2.8},
        {"name": "Instant Kill", "mana": 50, "power": 4.0}
    ]
}


def use_skill(player, enemy):

    class_name = player["name"]

    print("\n========== SKILLS ==========")

    player_skills = skills[class_name]

    for i, skill in enumerate(player_skills, 1):
        print(
            f"{i}. {skill['name']} "
            f"- Mana: {skill['mana']}"
        )

    print("0. Back")

    choice = input("\nChoose Skill: ")

    if choice == "0":
        return False

    if not choice.isdigit() or not 1 <= int(choice) <= 4:
        print("Invalid skill choice!")
        return False

    skill = player_skills[int(choice) - 1]

    if player["mana"] < skill["mana"]:
        print("\nNot enough Mana!")
        return False

    player["mana"] -= skill["mana"]

    if skill["name"] == "Instant Kill":

        if random.randint(1, 100) <= 10:
            enemy["hp"] = 0
            print("\nINSTANT KILL!")
            print("Enemy defeated!")
            return True

    damage = int(
        player["attack"] * skill["power"]
    ) - enemy["defense"]

    damage = max(1, damage)

    enemy["hp"] -= damage

    print("\nSkill Used:", skill["name"])
    print("Damage:", damage)
    print("Remaining Mana:", player["mana"])

    if enemy["hp"] < 0:
        enemy["hp"] = 0

    return True
