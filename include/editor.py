import os
import shutil
from .parser import MonsterFileParser


class MonsterFileEditor:
    def __init__(self, gamedata_path):
        """
        Initialize the Monster File Editor with the provided gamedata directory path.
        """
        self.gamedata_path = gamedata_path
        self.monster_file_path = os.path.join(gamedata_path, "monster.txt")
        self.modified_monster_file_path = os.path.join(gamedata_path, "monster_modified.txt")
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
        mf_parser = MonsterFileParser(self.gamedata_path)
        monsters = mf_parser.get_monsters()
        blow_methods = mf_parser.get_blow_methods()
        blow_effects = mf_parser.get_blow_effects()

        print(f"{len(monsters)} monsters read from file.")
        print(f"{len(blow_methods)} blow methods read from file.")
        print(f"{len(blow_effects)} blow effects read from file.\n")

        while True:
            print("\n--- Monster File Editor Menu ---")
            print("1. List Monsters to Edit")
            print("2. View Monster Attributes (Read-Only)")
            print("3. Edit and Save Monsters")
            print("4. Exit")
            choice = input("Select an option (1-4): ")

            if choice == '1':
                self.list_monsters(monsters)
            elif choice == '2':
                self.view_monster_attributes(monsters)
            elif choice == '3':
                self.edit_and_save_monsters(monsters, mf_parser)
            elif choice == '4':
                print("Exiting Monster File Editor.")
                break
            else:
                print("Invalid option. Please try again.")

    def list_monsters(self, monsters):
        print("\n--- Listing Monsters ---")
        for idx, monster in enumerate(monsters[:20], 1):  # Limiting to first 20 for brevity
            print(f"{idx}. {monster.name}")
        print(f"... and {len(monsters) - 20} more." if len(monsters) > 20 else "")

    def view_monster_attributes(self, monsters):
        name = input("Enter the monster name to view: ").strip()
        monster = next((m for m in monsters if m.name.lower() == name.lower()), None)
        if monster:
            print(f"\nName: {monster.name}")
            print(f"Speed: {monster.speed}")
            print(f"Hit Points: {monster.hit_points}")
            print(f"Experience: {monster.experience}")
            print(f"Blows: {monster.blows}")
            print(f"Flags: {monster.flags}")
            print(f"Flags Off: {monster.flags_off}")
            print(f"Description: {monster.description}")
            print(f"Light: {monster.light}")
            print(f"Depth: {monster.depth}")
        else:
            print("Monster not found.")

    def edit_and_save_monsters(self, monsters, mf_parser):
        while True:
            name = input("Enter the monster name to edit (or 'done' to finish): ").strip()
            if name.lower() == 'done':
                break
            monster = next((m for m in monsters if m.name.lower() == name.lower()), None)
            if not monster:
                print("Monster not found.")
                continue

            print(f"Editing {monster.name}")
            monster.speed = int(input(f"Speed ({monster.speed}): ") or monster.speed)
            monster.hit_points = int(input(f"Hit Points ({monster.hit_points}): ") or monster.hit_points)
            monster.experience = int(input(f"Experience ({monster.experience}): ") or monster.experience)
            monster.description = input(f"Description ({monster.description}): ") or monster.description

        mf_parser.save_monsters(monsters, self.modified_monster_file_path)
        print(f"Modified monsters saved to {self.modified_monster_file_path}")

        # Automatically replace the original monster.txt
        shutil.move(self.modified_monster_file_path, self.monster_file_path)
        print(f"{self.modified_monster_file_path} has been moved to overwrite {self.monster_file_path}")
