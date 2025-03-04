class Monster:
    def __init__(self):
        self.name = ""
        self.speed = 0
        self.hit_points = 0
        self.experience = 0
        self.blows = []  # List of dictionaries with method, effect, damage
        self.flags = set()
        self.flags_off = set()
        self.description = ""
        self.light = 0
        self.depth = 0
        self.shape = ""
        self.base = ""

    def __repr__(self):
        return f"Monster(name='{self.name}', speed={self.speed}, hit_points={self.hit_points}, base='{self.base}')"

sasanyal@silo:~/MFE-Editor/include$ ^C
sasanyal@silo:~/MFE-Editor/include$ cat parser.py
import os
from typing import List
from .monster import Monster


class MonsterFileParser:
    gamedata_path = ""
    monsters = []
    blow_methods = set()
    blow_effects = set()

    def __init__(self, gamedata_path: str):
        self.gamedata_path = gamedata_path
        monster_path = os.path.join(self.gamedata_path, "monster.txt")

        if not os.path.exists(monster_path):
            raise FileNotFoundError(
                f"Monster file not found at {monster_path}"
            )

        self.monsters = self.read_monsters(monster_path)

        related_data_parser = RelatedDataParser(self.gamedata_path)
        blow_methods, blow_effects = related_data_parser.get_related_data()
        self.blow_methods = blow_methods
        self.blow_effects = blow_effects

    def get_monsters(self):
        return self.monsters

    def get_blow_methods(self):
        return self.blow_methods

    def get_blow_effects(self):
        return self.blow_effects

    def read_monsters(self, monster_path: str):
        monsters = []
        current_monster = None

        with open(monster_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()

                if not line or line.startswith('#'):
                    continue

                if line.startswith('name:') and not line.endswith('<player>'):
                    if current_monster:
                        monsters.append(current_monster)
                    current_monster = Monster()
                    current_monster.name = line[5:].strip()
                elif current_monster and ':' in line:
                    attr, value = line.split(':', 1)
                    attr = attr.strip()
                    value = value.strip()

                    if attr == 'speed':
                        current_monster.speed = int(value)
                    elif attr == 'hit-points':
                        current_monster.hit_points = self._parse_hit_points(value)
                    elif attr == 'experience':
                        current_monster.experience = int(value)
                    elif attr == 'blow':
                        blow_parts = value.split(':')
                        blow_dict = {
                            'method': blow_parts[0].strip() if len(blow_parts) > 0 else '',
                            'effect': blow_parts[1].strip() if len(blow_parts) > 1 else '',
                            'damage': blow_parts[2].strip() if len(blow_parts) > 2 else ''
                        }
                        current_monster.blows.append(blow_dict)
                    elif attr == 'flags':
                        for flag in value.split('|'):
                            current_monster.flags.add(flag.strip())
                    elif attr == 'flags-off':
                        for flag in value.split('|'):
                            current_monster.flags_off.add(flag.strip())
                    elif attr == 'desc' or attr == 'description':
                        current_monster.description = value
                    elif attr == 'light':
                        current_monster.light = int(value)
                    elif attr == 'depth':
                        current_monster.depth = int(value)
                    elif attr == 'shape':
                        current_monster.shape = value
                    elif attr == 'base':
                        current_monster.base = value  # ✅ Minimal addition here

        if current_monster:
            monsters.append(current_monster)

        return monsters

    def _parse_hit_points(self, hp_str: str) -> int:
        if 'd' in hp_str:
            try:
                num_dice, dice_size = hp_str.split('d')
                return int(num_dice) * (int(dice_size) + 1) // 2
            except ValueError:
                return 0
        else:
            try:
                return int(hp_str)
            except ValueError:
                return 0


class RelatedDataParser:
    blow_methods = set()
    blow_effects = set()

    def __init__(self, gamedata_path: str):
        self.gamedata_path = gamedata_path

        blow_methods_path = os.path.join(self.gamedata_path, "blow_methods.txt")
        blow_effects_path = os.path.join(self.gamedata_path, "blow_effects.txt")

        self.blow_methods = self._read_blow_methods(blow_methods_path)
        self.blow_effects = self._read_blow_effects(blow_effects_path)

    def get_related_data(self):
        return self.blow_methods, self.blow_effects

    def _read_blow_methods(self, file_path: str):
        blow_methods = set()
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('name:'):
                        blow_methods.add(line[5:].strip())
        return blow_methods

    def _read_blow_effects(self, file_path: str):
        blow_effects = set()
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('name:'):
                        blow_effects.add(line[5:].strip())
        return blow_effects
