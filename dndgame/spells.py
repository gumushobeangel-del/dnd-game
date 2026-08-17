from __future__ import annotations

from dndgame.character import Character


class Spell:
    """Represent a spell that can be cast by a character.

    Attributes:
        name: Name of the spell.
        level: Required spell level.
        school: School of magic.
        spell_power: Amount of damage or power produced by the spell.
    """

    def __init__(
        self,
        name: str,
        level: int,
        school: str,
        spell_power: int,
    ) -> None:
        """Initialize a spell.

        Args:
            name: Spell name.
            level: Required spell level.
            school: School of magic.
            spell_power: Power of the spell.

        Raises:
            ValueError: If level or spell power is invalid.
        """
        if level < 1:
            raise ValueError("Spell level must be at least 1.")

        if spell_power < 0:
            raise ValueError("Spell power cannot be negative.")

        self.name = name
        self.level = level
        self.school = school
        self.spell_power = spell_power

    def cast(self, caster: Character, target: Character) -> int:
        """Cast the spell against a target.

        Args:
            caster: Character casting the spell.
            target: Character receiving the spell.

        Returns:
            Amount of damage dealt.
        """
        if not caster.is_alive():
            raise ValueError(f"{caster.name} cannot cast while defeated.")

        if not target.is_alive():
            raise ValueError(f"{target.name} is already defeated.")

        target.take_damage(self.spell_power)

        print(
            f"{caster.name} casts {self.name} on "
            f"{target.name} for {self.spell_power} damage!"
        )

        return self.spell_power


class SpellBook:
    """Store and retrieve spells available to a character.

    Example:
        >>> spellbook = SpellBook()
        >>> spellbook.add_spell(Spell("Fireball", 1, "Evocation", 6))
        >>> len(spellbook.get_available_spells(1))
        1
    """

    def __init__(self) -> None:
        """Initialize an empty spell book."""
        self.spells: list[Spell] = []

    def add_spell(self, spell: Spell) -> None:
        """Add a spell to the spell book.

        Args:
            spell: Spell to add.
        """
        self.spells.append(spell)

    def get_available_spells(
        self,
        spell_level: int,
    ) -> list[Spell]:
        """Return spells usable at the given level.

        Args:
            spell_level: Maximum spell level available.

        Returns:
            List of spells whose level is within the given limit.
        """
        if spell_level < 1:
            raise ValueError("Spell level must be at least 1.")

        return [
            spell
            for spell in self.spells
            if spell.level <= spell_level
        ]