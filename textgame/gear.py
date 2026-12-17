import random
sword = {'name': 'Sword', 'type': 'weapon', 'damage_range': (7,11), 'level_required': 1}
shield = {'name': 'Shield', 'type': 'armor', 'defense': 0.8, 'level_required': 1}
spear = {'name': 'Spear', 'type': 'weapon', 'damage_range': (5,15), 'level_required': 2}
helmet = {'name': 'Helmet', 'type': 'armor', 'defense': 0.8 , 'level_required': 2}
chestplate = {'name': 'Chestplate', 'type': 'armor', 'defense': 0.7, 'level_required': 3}
boots = {'name': 'Boots', 'type': 'armor', 'defense': 0.95, 'level_required': 1}
leggings = {'name': 'Leggings', 'type': 'armor', 'defense': 0.85, 'level_required': 2}

class Player:
    def __init__(self, name, level):
        self.name = name
        self.gear = []
        self.level = level
        self.health = 100+(level * 10)
        self.mana = 50+(level * 5)
        self.strength = 10 + (level * 2)
        self.defense = 5 + (level * 1)
        self.armor_check = {
            'helmet': (helmet in self.gear),
            'chestplate': (chestplate in self.gear),
            'boots': (boots in self.gear),
            'leggings': (leggings in self.gear)
            }

    def add_gear(self, gear):
        if self.level >= gear['level_required']:
            self.gear.append(gear)
            print(f"{gear['name']} added to {self.name}'s gear.")
        else:
            print(f"{self.name} does not meet the level requirement for {gear['name']}.")

    def get_armor_multiplier(self):
        multiplier = 1.0;
        for item in self.gear:
            if item['type'] == 'armor':
                multiplier *= item['defense']
        return multiplier
                

class Spider:
    def __init__(self, level):
        self.level = level
        self.health = 50 + (level * 5)
        self.damage = random.randint(5, 10) + (level * 2)
        self.defense = 2 + (level * 0.5)
    def attack(self, player):
        