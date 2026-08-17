import pytest

from dndgame.adventure import (
    choose_race,
    create_character,
    display_character,
    start_combat,
)
from dndgame.character import Character


def test_choose_race_human(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "1")

    result = choose_race()

    assert result == "Human"


def test_choose_race_elf(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "2")

    result = choose_race()

    assert result == "Elf"


def test_choose_race_dwarf(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda prompt: "3")

    result = choose_race()

    assert result == "Dwarf"


def test_choose_race_invalid_then_valid(monkeypatch):
    choices = iter(["5", "0", "2"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(choices),
    )

    result = choose_race()

    assert result == "Elf"


def test_create_character(monkeypatch):
    inputs = iter(["Aragorn", "1"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs),
    )

    def fake_roll_stats(self):
        self.stats = {
            "STR": 10,
            "DEX": 10,
            "CON": 10,
            "INT": 10,
            "WIS": 10,
            "CHA": 10,
        }

    monkeypatch.setattr(
        Character,
        "roll_stats",
        fake_roll_stats,
    )

    character = create_character()

    assert character.name == "Aragorn"
    assert character.race == "Human"
    assert character.base_hp == 10
    assert character.stats == {
        "STR": 11,
        "DEX": 11,
        "CON": 11,
        "INT": 11,
        "WIS": 11,
        "CHA": 11,
    }


def test_create_character_empty_name_then_valid(monkeypatch):
    inputs = iter(["", "Hero", "2"])

    monkeypatch.setattr(
        "builtins.input",
        lambda prompt: next(inputs),
    )

    def fake_roll_stats(self):
        self.stats = {
            "STR": 10,
            "DEX": 10,
            "CON": 10,
            "INT": 10,
            "WIS": 10,
            "CHA": 10,
        }

    monkeypatch.setattr(
        Character,
        "roll_stats",
        fake_roll_stats,
    )

    character = create_character()

    assert character.name == "Hero"
    assert character.race == "Elf"
    assert character.stats["DEX"] == 12


def test_display_character(capsys):
    character = Character("Hero", "Human", 10)

    character.stats = {
        "STR": 12,
        "DEX": 14,
        "CON": 10,
        "INT": 8,
        "WIS": 10,
        "CHA": 16,
    }

    character.max_hp = 10
    character.hp = 10

    display_character(character)

    output = capsys.readouterr().out

    assert "Hero the Human" in output
    assert "STR: 12 (+1)" in output
    assert "DEX: 14 (+2)" in output
    assert "INT: 8 (-1)" in output
    assert "HP: 10/10" in output


def test_start_combat_player_wins(monkeypatch):
    player = Character("Hero", "Human", 10)

    monkeypatch.setattr(
        "dndgame.adventure.create_goblin",
        lambda: object(),
    )

    class FakeCombat:
        def __init__(self, player, enemy):
            self.player = player
            self.enemy = enemy

        def fight(self):
            return True

    monkeypatch.setattr(
        "dndgame.adventure.Combat",
        FakeCombat,
    )

    result = start_combat(player)

    assert result is True


def test_start_combat_player_loses(monkeypatch):
    player = Character("Hero", "Human", 10)

    monkeypatch.setattr(
        "dndgame.adventure.create_goblin",
        lambda: object(),
    )

    class FakeCombat:
        def __init__(self, player, enemy):
            self.player = player
            self.enemy = enemy

        def fight(self):
            return False

    monkeypatch.setattr(
        "dndgame.adventure.Combat",
        FakeCombat,
    )

    result = start_combat(player)

    assert result is False