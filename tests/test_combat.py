import pytest

from dndgame.character import Character, Enemy
from dndgame.combat import Combat, create_goblin


def create_player():
    player = Character("Hero", "Human", 10)
    player.stats = {
        "STR": 12,
        "DEX": 14,
        "CON": 12,
        "INT": 10,
        "WIS": 10,
        "CHA": 10,
    }
    player.max_hp = 10
    player.hp = 10
    return player


def test_combat_creation():
    player = create_player()
    enemy = Enemy("Goblin", 5)

    combat = Combat(player, enemy)

    assert combat.player is player
    assert combat.enemy is enemy
    assert combat.round == 0
    assert combat.initiative_order == []


def test_roll_initiative(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 5)

    combat = Combat(player, enemy)

    rolls = iter([15, 10])

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: next(rolls),
    )

    order = combat.roll_initiative()

    assert order == [player, enemy]


def test_roll_initiative_enemy_first(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 5)

    combat = Combat(player, enemy)

    rolls = iter([5, 15])

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: next(rolls),
    )

    order = combat.roll_initiative()

    assert order == [enemy, player]


def test_attack_hits(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 10, 10)

    combat = Combat(player, enemy)

    rolls = iter([15, 4])

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: next(rolls),
    )

    damage = combat.attack(player, enemy)

    assert damage == 4
    assert enemy.hp == 6


def test_attack_misses(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 10, 20)

    combat = Combat(player, enemy)

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: 1,
    )

    damage = combat.attack(player, enemy)

    assert damage == 0
    assert enemy.hp == 10


def test_attack_rejects_defeated_attacker():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    player.hp = 0

    combat = Combat(player, enemy)

    with pytest.raises(ValueError):
        combat.attack(player, enemy)


def test_attack_rejects_defeated_defender():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    enemy.hp = 0

    combat = Combat(player, enemy)

    with pytest.raises(ValueError):
        combat.attack(player, enemy)


def test_combat_is_over_when_player_defeated():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    player.hp = 0

    combat = Combat(player, enemy)

    assert combat.is_over()


def test_combat_is_over_when_enemy_defeated():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    enemy.hp = 0

    combat = Combat(player, enemy)

    assert combat.is_over()


def test_combat_is_not_over():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    combat = Combat(player, enemy)

    assert not combat.is_over()


def test_winner_is_player():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    enemy.hp = 0

    combat = Combat(player, enemy)

    assert combat.winner() is player


def test_winner_is_enemy():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    player.hp = 0

    combat = Combat(player, enemy)

    assert combat.winner() is enemy


def test_winner_is_none_when_combat_continues():
    player = create_player()
    enemy = Enemy("Goblin", 10)

    combat = Combat(player, enemy)

    assert combat.winner() is None


def test_create_goblin():
    goblin = create_goblin()

    assert goblin.name == "Goblin"
    assert goblin.hp == 5
    assert goblin.max_hp == 5
    assert goblin.armor_class == 10
    assert goblin.stats["STR"] == 8
    assert goblin.stats["DEX"] == 12


def test_fight_player_wins(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 1, 10)

    combat = Combat(player, enemy)

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: 20,
    )

    result = combat.fight()

    assert result is True
    assert enemy.hp == 0
    assert combat.round >= 1


def test_fight_player_loses(monkeypatch):
    player = create_player()
    enemy = Enemy("Goblin", 10, 1)

    player.hp = 1

    combat = Combat(player, enemy)

    # Roll 1: player initiative
    # Roll 2: enemy initiative
    # Roll 3: enemy attack
    # Roll 4: enemy damage
    rolls = iter([1, 20, 20, 1])

    monkeypatch.setattr(
        "dndgame.combat.roll",
        lambda dice_type, number_of_dice: next(rolls),
    )

    result = combat.fight()

    assert result is False
    assert player.hp == 0
    assert combat.round >= 1