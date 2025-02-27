import os
from .parser import MonsterFileParser


class MonsterFileEditor:
    def __init__(self, gamedata_path):
        """
        Initialize the Monster File Editor with the provided gamedata directory path.

        Arguments:
            gamedata_path (str): Path to the Angband gamedata directory.
        """
        self.gamedata_path = gamedata_path
        self.clear_screen()
        self.print_intro()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_intro(self):
        with open("art.txt") as f:
            print(f.read())

    def run(self):
        """
        Main method to run the Monster File Editor.
        """

        # parse monsters file
        mf_parser = MonsterFileParser(self.gamedata_path)
        monsters = mf_parser.get_monsters()
        blow_methods = mf_parser.get_blow_methods()
        blow_effects = mf_parser.get_blow_effects()
        print(len(monsters), "monsters read from file.")
        print(len(blow_methods), "blow methods read from file.")
        print(len(blow_effects), "blow effects read from file.")
        print("")
