import os
from typing import List
from .monster import Monster


class MonsterFileParser:
    gamedata_path = ""
    monsters = []
    blow_methods = set()
    blow_effects = set()

    def __init__(self, gamedata_path: str):
        """
        Initialize the parser with the path to the gamedata directory and
        read the `monster.txt` file.

        Arguments:
            gamedata_path (str): Path to the Angband gamedata directory.
        """

        self.gamedata_path = gamedata_path
        monster_path = os.path.join(self.gamedata_path, "monster.txt")

        if not os.path.exists(monster_path):
            raise FileNotFoundError(
                f"Monster file not found at {monster_path}")

        # Load monsters file
        self.monsters = self.read_monsters(monster_path)

        # Load related files for validation
        related_data_parser = RelatedDataParser(self.gamedata_path)
        blow_methods, blow_effects = related_data_parser.get_related_data()
        self.blow_methods = blow_methods
        self.blow_effects = blow_effects

    def get_monsters(self):
        """
        Return the list of monsters.
        """
        return self.monsters

    def get_blow_methods(self):
        """
        Return the set of valid blow methods.
        """
        return self.blow_methods

    def get_blow_effects(self):
        """
        Return the set of valid blow effects.
        """
        return self.blow_effects

    def read_monsters(self, monster_path: str):
        """
        Read the `monster.txt` file and return a list of monsters.

        Arguments:
            monster_path (str): Path to the Angband `monsters.txt` file.
        """

        monsters = []
        current_monster = None

        with open(monster_path, 'r', encoding='utf-8') as f:
            for line in f:
                line = line.strip()

                # skip comments
                if not line or line.startswith('#'):
                    continue

                # check if this is a non-existent monster entry
                if line.startswith('name:') and not line.endswith('<player>'):
                    if current_monster:
                        monsters.append(current_monster)
                    current_monster = Monster()
                    current_monster.name = line[5:].strip()
                elif current_monster and ':' in line:
                    # parse attributes if it is an existent monster entry
                    attr, value = line.split(':', 1)
                    attr = attr.strip()
                    value = value.strip()

                    if attr == 'speed':
                        current_monster.speed = int(value)
                    elif attr == 'hit-points':
                        current_monster.hit_points = self._parse_hit_points(
                            value)
                    elif attr == 'experience':
                        current_monster.experience = int(value)
                    elif attr == 'blow':
                        # Parse blow in format: METHOD:EFFECT:DAMAGE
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
                        current_monster.base = value

        if current_monster:
            monsters.append(current_monster)

        return monsters

    def save_monsters(self, monsters: List[Monster], output_path: str):
        """
        Save the list of monsters back into a monster.txt-style file.
        """
        with open(output_path, 'w', encoding='utf-8') as f:
            for monster in monsters:
                f.write(f"name:{monster.name}\n")
                f.write(f"speed:{monster.speed}\n")
                f.write(f"hit-points:{monster.hit_points}\n")
                f.write(f"experience:{monster.experience}\n")

                for blow in monster.blows:
                    blow_str = blow['method']
                    if blow['effect']:
                        blow_str += f":{blow['effect']}"
                        if blow['damage']:
                            blow_str += f":{blow['damage']}"
                    f.write(f"blow:{blow_str}\n")

                if monster.flags:
                    f.write(f"flags:{' | '.join(monster.flags)}\n")

                if monster.flags_off:
                    f.write(f"flags-off:{' | '.join(monster.flags_off)}\n")

                if monster.description:
                    f.write(f"description:{monster.description}\n")

                if monster.light:
                    f.write(f"light:{monster.light}\n")

                f.write(f"depth:{monster.depth}\n")

                if monster.shape:
                    f.write(f"shape:{monster.shape}\n")

                if monster.base:
                    f.write(f"base:{monster.base}\n")

                f.write("\n")

    def _parse_hit_points(self, hp_str: str) -> int:
        """Parse hit points which can be a fixed number or dice notation.

        Arguments:
            hp_str (str): Hit points in dice notation string format.
        """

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

    def validate_monster(self, monster: Monster) -> bool:
        """Validate a monster's attributes.

        Arguments:
            monster (Monster): The monster object to validate.
        """

        # Validate speed (typically between 0-255)
        if not 0 <= monster.speed <= 255:
            return False

        # Validate blows (max 4)
        if len(monster.blows) > 4:
            return False

        # Validate blow formats
        for blow in monster.blows:
            method = blow.get('method', '')
            effect = blow.get('effect', '')

            # Check if method and effect exist in the respective files
            if self.blow_methods and method not in self.blow_methods:
                return False
            if effect and self.blow_effects and effect not in self.blow_effects:
                return False

        return True

    def save_monsters(self, monsters: List[Monster], output_path: str):
        """Save the monsters back to a file."""
        with open(output_path, 'w', encoding='utf-8') as f:
            for monster in monsters:
                f.write(f"name:{monster.name}\n")
                f.write(f"speed:{monster.speed}\n")
                f.write(f"hit-points:{monster.hit_points}\n")
                f.write(f"experience:{monster.experience}\n")

                for blow in monster.blows:
                    blow_str = blow['method']
                    if blow['effect']:
                        blow_str += f":{blow['effect']}"
                        if blow['damage']:
                            blow_str += f":{blow['damage']}"
                    f.write(f"blow:{blow_str}\n")

                if monster.flags:
                    f.write(f"flags:{' | '.join(monster.flags)}\n")

                if monster.flags_off:
                    f.write(f"flags-off:{' | '.join(monster.flags_off)}\n")

                if monster.description:
                    f.write(f"description:{monster.description}\n")

                if monster.light:
                    f.write(f"light:{monster.light}\n")

                f.write(f"depth:{monster.depth}\n")
                f.write("\n")  # Empty line between monsters


class RelatedDataParser:
    blow_methods = set()
    blow_effects = set()

    def __init__(self, gamedata_path: str):
        """
        Initialize the parser with the path to the gamedata directory and
        read the `blow_effects.txt` and `blow_methods.txt` file.
        """
        self.gamedata_path = gamedata_path

        blow_methods_path = os.path.join(
            self.gamedata_path, "blow_methods.txt")
        blow_effects_path = os.path.join(
            self.gamedata_path, "blow_effects.txt")

        self.blow_methods = self._read_blow_methods(blow_methods_path)
        self.blow_effects = self._read_blow_effects(blow_effects_path)

    def get_related_data(self):
        """
        Return read blow effects and blow methods.
        """
        return self.blow_methods, self.blow_effects

    def _read_blow_methods(self, file_path: str):
        """Load blow methods for validation purpose."""
        blow_methods = set()
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('name:'):
                        blow_methods.add(line[5:].strip())

        return blow_methods

    def _read_blow_effects(self, file_path: str):
        """Load blow effects for validation purpose."""
        blow_effects = set()
        if os.path.exists(file_path):
            with open(file_path, 'r', encoding='utf-8') as f:
                for line in f:
                    if line.startswith('name:'):
                        blow_effects.add(line[5:].strip())

        return blow_effects
