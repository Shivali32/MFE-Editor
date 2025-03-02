import os

# Path to monster.txt in SILO environment
MONSTER_FILE_PATH = "/u/sasanyal/angband/lib/gamedata/monster.txt"

class Monster:
    def __init__(self, name, speed, hit_points, experience, flags, flags_off, blows, desc):
        self.name = name
        self.speed = speed
        self.hit_points = hit_points
        self.experience = experience
        self.flags = flags
        self.flags_off = flags_off
        self.blows = blows
        self.desc = desc

def parse_monster_file():
    """ Reads monster.txt and parses monster data into a list of Monster objects. """
    monsters = []
    with open(MONSTER_FILE_PATH, "r", encoding="utf-8") as file:
        lines = file.readlines()

    monster = None
    for line in lines:
        line = line.strip()

        if line.startswith("name:"):
            if monster:
                monsters.append(monster)
            name = line.split("name:")[1].strip()
            monster = Monster(name, 0, 0, 0, [], [], [], "")

        elif monster:
            if line.startswith("speed:"):
                monster.speed = int(line.split("speed:")[1].strip())
            elif line.startswith("hit-points:"):
                monster.hit_points = int(line.split("hit-points:")[1].strip())
            elif line.startswith("experience:"):
                monster.experience = int(line.split("experience:")[1].strip())
            elif line.startswith("flags:"):
                monster.flags = line.split("flags:")[1].strip().split("|")
            elif line.startswith("flags-off:"):
                monster.flags_off = line.split("flags-off:")[1].strip().split("|")
            elif line.startswith("blows:"):
                monster.blows = line.split("blows:")[1].strip().split("|")
            elif line.startswith("desc:"):
                monster.desc = line.split("desc:")[1].strip()

    if monster:
        monsters.append(monster)
    return monsters

def list_monsters(monsters):
    """ Allows user to search or filter monsters to edit. """
    while True:
        print("\nMonster Selection Menu:")
        print("1. Search by name")
        print("2. Paginated list (10 per page)")
        print("3. Show all")
        print("4. Exit")

        choice = input("Enter choice (1-4): ").strip()

        if choice == "1":
            search_name = input("Enter monster name (or part of it): ").strip().lower()
            results = [m for m in monsters if search_name in m.name.lower()]
            if results:
                return select_monster_from_list(results)
            else:
                print("No monsters found.")

        elif choice == "2":
            return paginated_selection(monsters)

        elif choice == "3":
            return select_monster_from_list(monsters)

        elif choice == "4":
            return None  # Exit

        else:
            print("Invalid input. Try again.")

def select_monster_from_list(monsters):
    """ Displays and allows user to select a monster from a list. """
    print("\nAvailable Monsters:")
    for i, monster in enumerate(monsters, 1):
        print(f"{i}. {monster.name}")

    choice = input("Enter monster number to edit: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(monsters):
        return monsters[int(choice) - 1]
    else:
        print("Invalid selection.")
        return None

def paginated_selection(monsters, per_page=10):
    """ Allows paginated browsing for monster selection. """
    total = len(monsters)
    page = 0

    while True:
        start = page * per_page
        end = min(start + per_page, total)

        print(f"\nMonsters ({start+1}-{end}/{total}):")
        for i in range(start, end):
            print(f"{i+1}. {monsters[i].name}")

        print("\nOptions: [N]ext | [P]revious | [S]elect | [E]xit")
        action = input("Enter choice: ").strip().lower()

        if action == "n" and end < total:
            page += 1
        elif action == "p" and page > 0:
            page -= 1
        elif action == "s":
            return select_monster_from_list(monsters)
        elif action == "e":
            return None
        else:
            print("Invalid input.")

def view_monster_attributes(monster):
    """ Displays selected monster's attributes. """
    print("\nMonster Attributes")
    print(f"Name: {monster.name}")
    print(f"Speed: {monster.speed}")
    print(f"Hit Points: {monster.hit_points}")
    print(f"Experience: {monster.experience}")
    print(f"Flags: {', '.join(monster.flags) if monster.flags else 'None'}")
    print(f"Flags-Off: {', '.join(monster.flags_off) if monster.flags_off else 'None'}")
    print(f"Blows: {', '.join(monster.blows) if monster.blows else 'None'}")
    print(f"Description: {monster.desc}\n")

# MAIN EXECUTION
if __name__ == "__main__":
    if not os.path.exists(MONSTER_FILE_PATH):
        print(f"Error: Monster file not found at {MONSTER_FILE_PATH}")
        exit(1)

    print("Loading monsters from monster.txt...")
    monsters = parse_monster_file()

    while True:
        selected_monster = list_monsters(monsters)
        if selected_monster:
            view_monster_attributes(selected_monster)
        else:
            print("Exiting program.")
            break
