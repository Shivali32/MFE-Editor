import os
from .parser import MonsterFileParser


class MonsterFileEditor:
    def __init__(self, gamedata_path):
        """
        Initialize the Monster File Editor with the provided gamedata directory path.
        """
        self.gamedata_path = gamedata_path
        self.monsters = []
        self.parser = None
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
        self.parser = MonsterFileParser(self.gamedata_path)
        self.monsters = self.parser.get_monsters()

        print(f"{len(self.monsters)} monsters loaded from monster.txt.")
        self.main_menu()

    def main_menu(self):
        while True:
            print("\nMain Menu")
            print("1. View Monsters")
            print("2. Edit Monsters")
            print("3. Exit")

            choice = input("Enter your choice: ").strip()
            if choice == '1':
                self.view_monsters()
            elif choice == '2':
                self.edit_monsters()
            elif choice == '3':
                print("Exiting the Monster File Editor.")
                break
            else:
                print("Invalid choice. Please enter 1, 2, or 3.")

    def view_monsters(self):
        print("\nList of Monsters (View Only):")
        for idx, monster in enumerate(self.monsters, 1):
            print(f"{idx}. {monster.name}")

        input("\nPress Enter to return to the main menu...")

    def edit_monsters(self):
        while True:
            print("\nSelect a Monster to Edit:")
            for idx, monster in enumerate(self.monsters, 1):
                print(f"{idx}. {monster.name}")

            print(f"{len(self.monsters)+1}. Return to Main Menu")

            try:
                choice = int(input("Enter your choice: ").strip())
                if choice == len(self.monsters) + 1:
                    break
                elif 1 <= choice <= len(self.monsters):
                    self.edit_monster_attributes(self.monsters[choice - 1])
                else:
                    print("Invalid choice. Please select a valid monster.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    def edit_monster_attributes(self, monster):
        print(f"\nEditing {monster.name}")
        print("Leave blank to keep current value.")

        new_name = input(f"Name [{monster.name}]: ").strip()
        if new_name:
            monster.name = new_name

        new_speed = input(f"Speed [{monster.speed}]: ").strip()
        if new_speed.isdigit():
            monster.speed = int(new_speed)

        new_hp = input(f"Hit Points [{monster.hit_points}]: ").strip()
        if new_hp.isdigit():
            monster.hit_points = int(new_hp)

        new_exp = input(f"Experience [{monster.experience}]: ").strip()
        if new_exp.isdigit():
            monster.experience = int(new_exp)

        new_desc = input(f"Description [{monster.description}]: ").strip()
        if new_desc:
            monster.description = new_desc

        print(f"\n{monster.name} updated successfully.")

        save = input("Save changes to monster.txt? (y/n): ").strip().lower()
        if save == 'y':
            self.save_monsters()

    def save_monsters(self):
        modified_path = os.path.join(self.gamedata_path, "monster_modified.txt")
        self.parser.save_monsters(self.monsters, modified_path)
        print(f"Monsters saved to {modified_path}")

        replace = input("Replace original monster.txt with modified version? (y/n): ").strip().lower()
        if replace == 'y':
            original_path = os.path.join(self.gamedata_path, "monster.txt")
            os.replace(modified_path, original_path)
            print("Original monster.txt replaced successfully.")
