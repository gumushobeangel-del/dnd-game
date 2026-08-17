from __future__ import annotations

from dndgame.character import Character, Enemy
from dndgame.dice import roll


class Combat:
    """Manage combat between a player character and an enemy.

    The combat system handles initiative, attacks, damage, and
    determining when combat has ended.

    Example:
        >>> player = Character("Hero", "Human", 10)
        >>> player.stats = {
        ...     "STR": 12,
        ...     "DEX": 14,
        ...     "CON": 12,
        ...     "INT": 10,
        ...     "WIS": 10,
        ...     "CHA": 10,
        ... }
        >>> enemy = Enemy("Goblin", 5)
        >>> combat = Combat(player, enemy)
    """

    def __init__(self, player: Character, enemy: Enemy) -> None:
        """Initialize a combat encounter.

        Args:
            player: Character controlled by the player.
            enemy: Enemy fighting the player.
        """
        self.player = player
        self.enemy = enemy
        self.round = 0
        self.initiative_order: list[Character] = []

    def roll_initiative(self) -> list[Character]:
        """Determine the order in which combatants act.

        Initiative is determined by rolling a d20 and adding
        the Dexterity modifier.

        Returns:
            Combatants ordered from first to last.
        """
        player_init = (
            roll(20, 1)
            + self.player.get_modifier("DEX")
        )

        enemy_init = (
            roll(20, 1)
            + self.enemy.get_modifier("DEX")
        )

        self.initiative_order = sorted(
            [self.player, self.enemy],
            key=lambda character: (
                roll(20, 0)
                if False
                else character.get_modifier("DEX")
            ),
            reverse=True,
        )

        # Recalculate using the actual initiative values.
        if player_init >= enemy_init:
            self.initiative_order = [self.player, self.enemy]
        else:
            self.initiative_order = [self.enemy, self.player]

        return self.initiative_order

    def attack(
        self,
        attacker: Character,
        defender: Character,
    ) -> int:
        """Perform an attack against another character.

        Args:
            attacker: Character making the attack.
            defender: Character being attacked.

        Returns:
            Damage dealt. Returns zero if the attack misses.

        Raises:
            ValueError: If either combatant is already defeated.
        """
        if not attacker.is_alive():
            raise ValueError(f"{attacker.name} is defeated.")

        if not defender.is_alive():
            raise ValueError(f"{defender.name} is already defeated.")

        attack_roll = (
            roll(20, 1)
            + attacker.get_modifier("STR")
        )

        if attack_roll >= defender.armor_class:
            damage = roll(6, 1)
            defender.take_damage(damage)

            print(
                f"{attacker.name} hits {defender.name} "
                f"for {damage} damage!"
            )

            return damage

        print(f"{attacker.name} missed!")

        return 0

    def is_over(self) -> bool:
        """Return whether the combat has ended.

        Returns:
            True if either combatant has been defeated.
        """
        return not self.player.is_alive() or not self.enemy.is_alive()

    def winner(self) -> Character | None:
        """Return the winning combatant.

        Returns:
            The surviving character, or None if combat is not finished.
        """
        if not self.is_over():
            return None

        if self.player.is_alive():
            return self.player

        if self.enemy.is_alive():
            return self.enemy

        return None

    def fight(self) -> bool:
        """Run an automatic combat encounter.

        Returns:
            True when the player wins, otherwise False.
        """
        self.round = 0
        self.roll_initiative()

        while not self.is_over():
            self.round += 1
            print(f"\n--- Round {self.round} ---")

            for attacker in self.initiative_order:
                if self.is_over():
                    break

                defender = (
                    self.enemy
                    if attacker is self.player
                    else self.player
                )

                self.attack(attacker, defender)

        return self.player.is_alive()


def create_goblin() -> Enemy:
    """Create a standard goblin enemy.

    Returns:
        A goblin with 5 HP and an armor class of 10.
    """
    goblin = Enemy("Goblin", 5, 10)

    goblin.stats["STR"] = 8
    goblin.stats["DEX"] = 12

    return goblin