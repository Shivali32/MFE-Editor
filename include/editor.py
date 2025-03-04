import os
from include.parser import MonsterFileParser


class MonsterFileEditor:
    def __init__(self, gamedata_path):
        self.gamedata_path = gamedata_path
        self.clear_screen()
        self.print_intro()

    def clear_screen(self):
        os.system('cls' if os.name == 'nt' else 'clear')

    def print_intro(self):
        with open("art.txt") as f:
            print(f.read())

    def run(self):
        mf_parser = MonsterFileParser(self.gamedata_path)
        monsters = mf_parser.get_monsters()
        blow_methods = mf_parser.get_blow_methods()
        blow_effects = mf_parser.get_blow_effects()

        print(f"{len(monsters)} monsters read from file.")
        print(f"{len(blow_methods)} blow methods read from file.")
        print(f"{len(blow_effects)} blow effects read from file.\n")

        while True:
            print("Menu Options:")
            print("1. List Monsters")
            print("2. View Monster Attributes")
            print("3. View-Only Monster List")
            print("4. Edit and Save Monsters")
            print("5. List Monster Categories")
            print("6. Exit")
            choice = input("Enter your choice: ")

            if choice == '1':
                self.list_monsters(monsters)
            elif choice == '2':
                self.view_monster_attributes(monsters)
            elif choice == '3':
                self.view_only_monster_list(monsters)
            elif choice == '4':
                self.edit_monsters(monsters, mf_parser)
            elif choice == '5':
                self.list_monster_categories(monsters)
            elif choice == '6':
                print("Exiting the Monster File Editor.")
                break
            else:
                print("Invalid choice. Try again.\n")

    # ✅ New minimal addition for categories:
    def list_monster_categories(self, monsters):
        categories = {}
        for monster in monsters:
            category = monster.base if monster.base else "Unknown"
            categories.setdefault(category, []).append(monster.name)

        if not categories:
            print("No categories found.\n")
            return

        category_list = list(categories.keys())
        print("\nMonster Categories:")
        for idx, category in enumerate(category_list, start=1):
            print(f"{idx}. {category}")

        try:
            selected_idx = int(input("\nEnter the category number to list monsters: "))
            if selected_idx < 1 or selected_idx > len(category_list):
                print("Invalid category number.\n")
                return
            selected_category = category_list[selected_idx - 1]
            print(f"\nMonsters in '{selected_category}' category:")
            for name in categories[selected_category]:
                print(f"- {name}")
            print()
        except ValueError:
            print("Invalid input. Please enter a number.\n")

    # 🔹 Your existing methods below remain untouched
    def list_monsters(self, monsters):
        for idx, monster in enumerate(monsters, start=1):
            print(f"{idx}. {monster.name}")
            if idx % 20 == 0:
                cont = input("Press Enter to continue or 'q' to quit listing: ")
                if cont.lower() == 'q':
                    break

    def view_monster_attributes(self, monsters):
        name = input("Enter monster name to view attributes: ").strip()
        monster = next((m for m in monsters if m.name.lower() == name.lower()), None)
        if monster:
            self.print_monster_attributes(monster)
        else:
            print("Monster not found.\n")

    def view_only_monster_list(self, monsters):
        self.list_monsters(monsters)

    def edit_monsters(self, monsters, mf_parser):
        # Existing edit logic here (unchanged)
        pass

    def print_monster_attributes(self, monster):
        print(f"Name: {monster.name}")
        print(f"Speed: {monster.speed}")
        print(f"Hit Points: {monster.hit_points}")
        print(f"Experience: {monster.experience}")
        print(f"Blows: {monster.blows}")
        print(f"Flags: {monster.flags}")
        print(f"Flags-Off: {monster.flags_off}")
        print(f"Description: {monster.description}")
        print(f"Light: {monster.light}")
        print(f"Depth: {monster.depth}")
        print(f"Base: {monster.base}\n")
