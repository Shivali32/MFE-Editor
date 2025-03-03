import os
from .editor import MonsterFileEditor

class MonsterFileValidator:
    def __init__(self, monsters, blow_methods, blow_effects):
        self.monsters = monsters
        self.blow_methods = blow_methods
        self.blow_effects = blow_effects

    def validate_monsters(self):
        """Validate all monsters in the list and return invalid monsters"""
        invalid_monsters = []
        for monster in self.monsters:
            if not self.validate_monster(monster):
                invalid_monsters.append(monster)

        return invalid_monsters
    
    def validate_monster(self, monster):
        """Validate a single monster's attributes"""
        if not monster.name or not isinstance(monster.name, str):
            return False
        
        if not (0 <= monster.speed <= 255):
            return False
        
        if not (monster.hit_points > 0):
            return False
        
        if not (monster.experience >= 0):
            return False

        if not (monster.depth >= 0):
            return False
        
        if not self.validate_blows(monster.blows):
            return False

        return True

    def validate_blows(self, blows):
        """Ensure blows are in valid format and use valid methods/effects."""
        if len(blows) > 4:
            return False

        for blow in blows:
            method = blow.get('method', '')
            effect = blow.get('effect', '')

            if method and method not in self.blow_methods:
                return False
            if effect and effect not in self.blow_effects:
                return False

        return True