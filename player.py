
def create_player():

    print("\n===== CHARACTER CREATION =====")

    name = input("Enter your name: ")

    print("\nChoose Your Class")
    print("1. Warrior")
    print("2. Mage")
    print("3. Archer")
    print("4. Assassin")

    classes = {
        "1": {"name": "Warrior", "hp": 200, "mana": 50,
              "attack": 30, "defense": 25, "crit": 5},

        "2": {"name": "Mage", "hp": 120, "mana": 200,
              "attack": 35, "defense": 10, "crit": 15},

        "3": {"name": "Archer", "hp": 150, "mana": 100,
              "attack": 25, "defense": 15, "crit": 25},

        "4": {"name": "Assassin", "hp": 100, "mana": 120,
              "attack": 40, "defense": 8, "crit": 35}
    }

    while True:
        choice = input("\nEnter class number: ")

        if choice in classes:
            break

        print("Invalid choice! Try again.")

    player = classes[choice].copy()

    player["player_name"] = name
    player["level"] = 1
    player["exp"] = 0
    player["gold"] = 100
    player["max_hp"] = player["hp"]
    player["max_mana"] = player["mana"]

    print("\nCharacter Created Successfully!")
    print("Name:", name)
    print("Class:", player["name"])
    print("HP:", player["hp"])
    print("Mana:", player["mana"])
    print("Attack:", player["attack"])
    print("Defense:", player["defense"])

    return player
