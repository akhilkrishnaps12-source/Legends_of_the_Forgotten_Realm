
import random
from enemies import get_enemy
from skills import use_skill


def start_battle(player):

    while player["hp"] > 0:

        enemy = get_enemy(player["level"])

        print("\n================================")
        print("          BATTLE START")
        print("================================")

        print("Enemy:", enemy["name"])
        print("Enemy HP:", enemy["hp"])

        while player["hp"] > 0 and enemy["hp"] > 0:

            print("\n================================")
            print("Your HP:", player["hp"], "/", player["max_hp"])
            print("Your Mana:", player["mana"], "/", player["max_mana"])
            print("Enemy:", enemy["name"])
            print("Enemy HP:", enemy["hp"])
            print("================================")

            print("\n1. Attack")
            print("2. Skills")
            print("3. Heal")
            print("4. Use Potion")
            print("5. Defend")
            print("6. Inventory")
            print("7. View Stats")
            print("8. Run Away")

            choice = input("\nChoose action: ")

            if choice == "1":

                damage = max(1, player["attack"] - enemy["defense"])

                if random.randint(1, 100) <= player["crit"]:
                    damage *= 2
                    print("\nCRITICAL HIT!")

                enemy["hp"] -= damage

                print("\nYou attacked!")
                print("Damage:", damage)

            elif choice == "2":

                success = use_skill(player, enemy)

                if not success:
                    continue

            elif choice == "5":

                damage = max(1, enemy["attack"] - player["defense"])
                damage = max(1, damage // 2)

                player["hp"] -= damage

                print("\nYou defended!")
                print("Damage received:", damage)

                continue

            elif choice == "7":

                print("\n===== PLAYER STATS =====")
                print("Name:", player["player_name"])
                print("Class:", player["name"])
                print("Level:", player["level"])
                print("EXP:", player["exp"])
                print("Gold:", player["gold"])
                print("HP:", player["hp"])
                print("Mana:", player["mana"])

                continue

            elif choice == "8":

                print("\nYou escaped!")
                return

            else:

                print("\nInvalid choice!")
                continue

            if enemy["hp"] > 0:

                damage = max(1, enemy["attack"] - player["defense"])
                player["hp"] -= damage

                print("\nEnemy attacked!")
                print("Damage received:", damage)

        if player["hp"] <= 0:
            break

        print("\n================================")
        print("         ENEMY DEFEATED!")
        print("================================")

        player["exp"] += 50
        player["gold"] += 30

        print("EXP received: 50")
        print("Gold received: 30")

        required_exp = player["level"] * 100

        while player["exp"] >= required_exp:

            player["exp"] -= required_exp
            player["level"] += 1

            player["max_hp"] += 20
            player["max_mana"] += 10
            player["attack"] += 5
            player["defense"] += 3

            player["hp"] = player["max_hp"]
            player["mana"] = player["max_mana"]

            print("\n================================")
            print("             LEVEL UP!")
            print("================================")
            print("New Level:", player["level"])
            print("New HP:", player["max_hp"])
            print("New Mana:", player["max_mana"])
            print("New Attack:", player["attack"])
            print("New Defense:", player["defense"])

            required_exp = player["level"] * 100

        print("\nNext enemy is coming...")


    print("\n================================")
    print("       GAME OVER!")
    print("================================")
