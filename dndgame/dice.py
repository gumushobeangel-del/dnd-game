import random


def roll(dice_type: int, number_of_dice: int) -> int:
    """Roll one or more dice and return their total."""
    if dice_type <= 0:
        raise ValueError("Dice type must be greater than zero.")

    if number_of_dice <= 0:
        raise ValueError("Number of dice must be greater than zero.")

    rolls = [
        random.randint(1, dice_type)
        for _ in range(number_of_dice)
    ]

    total = sum(rolls)

    print(
        f"Rolling {number_of_dice}d{dice_type}: "
        f"{rolls} = {total}"
    )

    return total


def roll_with_advantage(dice_type: int) -> int:
    """Roll a die twice and return the highest result."""
    roll1 = roll(dice_type, 1)
    roll2 = roll(dice_type, 1)

    return max(roll1, roll2)


def roll_with_disadvantage(dice_type: int) -> int:
    """Roll a die twice and return the lowest result."""
    roll1 = roll(dice_type, 1)
    roll2 = roll(dice_type, 1)

    return min(roll1, roll2)