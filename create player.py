
def level_up(player):

    if player["exp"] >= 100:

        player["level"] += 1
        player["exp"] -= 100

        player["max_hp"] += 20
        player["hp"] = player["max_hp"]

        player["attack"] += 5
        player["defense"] += 3

        print("\n================================")
        print("          LEVEL UP!")
        print("================================")
        print("New Level:", player["level"])
        print("HP Increased!")
        print("Attack Increased!")
        print("Defense Increased!")
