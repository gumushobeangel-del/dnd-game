from dndgame.adventure import (
    create_character,
    display_character,
    start_combat,
)


def get_menu_choice() -> str:
    """Get and validate a menu choice from the player.

    Returns:
        A valid menu choice.
    """
    while True:
        print("\nWhat would you like to do?")
        print("1. Fight a goblin")
        print("2. View character")
        print("3. Quit")

        choice = input("Enter choice (1-3): ").strip()

        if choice in {"1", "2", "3"}:
            return choice

        print("Invalid choice. Please enter 1, 2, or 3.")


def main() -> None:
    """Run the D&D adventure game."""
    player = create_character()

    while player.is_alive():
        choice = get_menu_choice()

        if choice == "1":
            victory = start_combat(player)

            if victory:
                print("You defeated the goblin!")
            else:
                print("You were defeated!")

        elif choice == "2":
            display_character(player)

        elif choice == "3":
            print("Thanks for playing!")
            break


if __name__ == "__main__":
    main()