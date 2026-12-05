
print("CORRECT MAIN.PY RUNNING")
print("GAME STARTED")

from player import create_player
from battle import start_battle


def main_menu():

    while True:

        print("\n================================")
        print("     LEGENDS OF THE FORGOTTEN REALM")
        print("================================")

        print("1. New Game")
        print("2. Continue")
        print("3. Instructions")
        print("4. Exit")

        choice = input("\nEnter your choice: ")

        if choice == "1":

            print("\nStarting New Game...")

            player = create_player()

            if player:
                start_battle(player)

        elif choice == "2":

            print("\nNo saved game found!")
            print("Please start a New Game first.")

        elif choice == "3":

            print("\n========== INSTRUCTIONS ==========")
            print("Welcome to Eldoria!")
            print("Defeat monsters and save the kingdom.")
            print("Choose your character and fight enemies.")
            print("Use skills and potions to survive.")
            print("Defeat powerful bosses to save Eldoria!")

        elif choice == "4":

            print("\nThank you for playing!")
            break

        else:

            print("\nInvalid choice! Try again.")


if __name__ == "__main__":
    main_menu()
