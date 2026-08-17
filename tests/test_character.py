import pytest

from dndgame.character import Character, Enemy


def test_character_creation():
    character = Character("Aragorn", "Human", 10)

    assert character.name == "Aragorn"
    assert character.race == "Human"
    assert character.base_hp == 10
    assert character.level == 1
    assert character.armor_class == 10


def test_character_rejects_empty_name():
    with pytest.raises(ValueError):
        Character("", "Human", 10)


def test_character_rejects_invalid_race():
    with pytest.raises(ValueError):
        Character("Aragorn", "Orc", 10)


def test_character_rejects_invalid_hp():
    with pytest.raises(ValueError):
        Character("Aragorn", "Human", 0)


def test_get_modifier():
    character = Character("Aragorn", "Human", 10)
    character.stats["STR"] = 14

    assert character.get_modifier("STR") == 2


def test_get_modifier_raises_for_missing_stat():
    character = Character("Aragorn", "Human", 10)

    with pytest.raises(KeyError):
        character.get_modifier("STR")


def test_roll_stats(monkeypatch):
    character = Character("Aragorn", "Human", 10)

    monkeypatch.setattr(
        "dndgame.character.roll",
        lambda dice_type, number_of_dice: 15,
    )

    character.roll_stats()

    assert len(character.stats) == 6
    assert all(value == 15 for value in character.stats.values())
    assert character.max_hp == 12
    assert character.hp == 12


def test_human_racial_bonus():
    character = Character("Aragorn", "Human", 10)
    character.stats = {
        "STR": 10,
        "DEX": 10,
        "CON": 10,
        "INT": 10,
        "WIS": 10,
        "CHA": 10,
    }

    character.apply_racial_bonuses()

    assert all(value == 11 for value in character.stats.values())


def test_elf_racial_bonus():
    character = Character("Legolas", "Elf", 10)
    character.stats = {
        "STR": 10,
        "DEX": 10,
        "CON": 10,
        "INT": 10,
        "WIS": 10,
        "CHA": 10,
    }

    character.apply_racial_bonuses()

    assert character.stats["DEX"] == 12
    assert character.stats["STR"] == 10


def test_dwarf_racial_bonus():
    character = Character("Gimli", "Dwarf", 10)
    character.stats = {
        "STR": 10,
        "DEX": 10,
        "CON": 10,
        "INT": 10,
        "WIS": 10,
        "CHA": 10,
    }

    character.apply_racial_bonuses()

    assert character.stats["CON"] == 12
    assert character.stats["STR"] == 10


def test_character_takes_damage():
    character = Character("Hero", "Human", 10)
    character.hp = 10

    character.take_damage(4)

    assert character.hp == 6


def test_damage_cannot_be_negative():
    character = Character("Hero", "Human", 10)

    with pytest.raises(ValueError):
        character.take_damage(-1)


def test_character_can_heal():
    character = Character("Hero", "Human", 10)
    character.max_hp = 10
    character.hp = 5

    character.heal(3)

    assert character.hp == 8


def test_healing_cannot_be_negative():
    character = Character("Hero", "Human", 10)

    with pytest.raises(ValueError):
        character.heal(-1)


def test_character_cannot_exceed_max_hp():
    character = Character("Hero", "Human", 10)
    character.max_hp = 10
    character.hp = 8

    character.heal(10)

    assert character.hp == 10


def test_character_is_alive():
    character = Character("Hero", "Human", 10)

    character.hp = 1
    assert character.is_alive()

    character.hp = 0
    assert not character.is_alive()


def test_enemy_creation():
    enemy = Enemy("Goblin", 10, 12)

    assert enemy.name == "Goblin"
    assert enemy.hp == 10
    assert enemy.max_hp == 10
    assert enemy.armor_class == 12
    assert enemy.stats["STR"] == 10


def test_enemy_rejects_invalid_armor_class():
    with pytest.raises(ValueError):
        Enemy("Goblin", 10, 0)