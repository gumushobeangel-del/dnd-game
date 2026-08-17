from __future__ import annotations

from dndgame.character import Character
from dndgame.combat import Combat, create_goblin


def create_character() -> Character:
    """Create a character using information entered by the player.

    Returns:
        The newly created character.
    """
    print("Welcome to D&D Adventure!")

    name = input("Enter your character's name: ").strip()

    while not name:
        print("Name cannot be empty.")
        name = input("Enter your character's name: ").strip()

    race = choose_race()

    character = Character(name, race, 10)
    character.roll_stats()
    character.apply_racial_bonuses()

    return character


def choose_race() -> str:
    """Ask the player to choose a character race.

    Returns:
        The selected race.
    """
    races = {
        "1": "Human",
        "2": "Elf",
        "3": "Dwarf",
    }

    print("\nChoose your race:")
    print("1. Human (+1 to all stats)")
    print("2. Elf (+2 DEX)")
    print("3. Dwarf (+2 CON)")

    while True:
        choice = input("Enter choice (1-3): ").strip()

        if choice in races:
            return races[choice]

        print("Invalid choice. Please enter 1, 2, or 3.")


def display_character(character: Character) -> None:
    """Display the character's current information.

    Args:
        character: Character whose information should be displayed.
    """
    print(f"\n{character.name} the {character.race}")
    print("\nStats:")

    for stat, value in character.stats.items():
        modifier = character.get_modifier(stat)
        sign = "+" if modifier >= 0 else ""
        print(f"{stat}: {value} ({sign}{modifier})")

    print(f"\nHP: {character.hp}/{character.max_hp}")


def start_combat(player: Character) -> bool:
    """Start a combat encounter against a goblin.

    Args:
        player: Player character.

    Returns:
        True if the player wins, otherwise False.
    """
    print("\nA goblin appears!")

    goblin = create_goblin()
    combat = Combat(player, goblin)

    return combat.fight()
