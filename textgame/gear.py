from typing import Any
import random

sword: dict[str, str | tuple[int, int] | int] = {'name': 'Sword', 'type': 'weapon', 'damage_range': (7,11), 'level_required': 1}
shield: dict[str, str | float | int] = {'name': 'Shield', 'type': 'armor', 'defense': 0.8, 'level_required': 1}
spear: dict[str, str | tuple[int, int] | int] = {'name': 'Spear', 'type': 'weapon', 'damage_range': (5,15), 'level_required': 2}
helmet: dict[str, str | float | int] = {'name': 'Helmet', 'type': 'armor', 'defense': 0.8 , 'level_required': 2}
chestplate: dict[str, str | float | int] = {'name': 'Chestplate', 'type': 'armor', 'defense': 0.7, 'level_required': 3}
boots: dict[str, str | float | int] = {'name': 'Boots', 'type': 'armor', 'defense': 0.95, 'level_required': 1}
leggings: dict[str, str | float | int] = {'name': 'Leggings', 'type': 'armor', 'defense': 0.85, 'level_required': 2}

class Player:
    def __init__(self, name, level) -> None:  # pyright: ignore[reportUnknownParameterType, reportMissingParameterType]
        self.name = name
        self.gear: list[Any] = []
        self.level = level
        self.health: Any = 100+(level * 10)
        self.mana: Any = 50+(level * 5)
        self.strength: Any = 10 + (level * 2)
        self.defense: Any = 5 + (level * 1)
        self.armor_check: dict[str, bool] = {
            'helmet': (helmet in self.gear),
            'chestplate': (chestplate in self.gear),
            'boots': (boots in self.gear),
            'leggings': (leggings in self.gear)
            }

    def add_gear(self, gear) -> None:
        if self.level >= gear['level_required']:
            self.gear.append(gear)
            print(f"{gear['name']} added to {self.name}'s gear.")
        else:
            print(f"{self.name} does not meet the level requirement for {gear['name']}.")

    def get_armor_multiplier(self) -> float | Any:
        multiplier: float = 1.0;
        for item in self.gear:
            if item['type'] == 'armor':
                multiplier *= item['defense']
        return multiplier
                

class Spider:
    def __init__(self, level) -> None:
        self.level = level
        self.health: Any = 50 + (level * 5)
        self.damage: Any = random.randint(a=5, b=10) + (level * 2)
        self.defense: Any = 2 + (level * 0.5)
    def attack(self, player) -> None:
        