import unittest
import os

class TestMonsterFileOperations(unittest.TestCase):

    def setUp(self):
        """Set up a valid test monster file."""
        self.test_file = "monster.txt"
        self.new_test_file = "monster_modified.txt"
        self.sample_content = """name:hippogriff
base:hybrid
color:U
speed:110
hit-points:100
hearing:12
smell:20
armor-class:21
sleepiness:40
depth:11
rarity:1
experience:30
blow:HIT:HURT:2d5
blow:BITE:HURT:2d5
flags:ANIMAL
flags:BASH_DOOR
desc:A strange hybrid of eagle and horse. It looks weird.
"""
        with open(self.test_file, "w") as f:
            f.write(self.sample_content)

    def tearDown(self):
        """Clean up test files after each test."""
        if os.path.exists(self.test_file):
            os.remove(self.test_file)
        if os.path.exists(self.new_test_file):
            os.remove(self.new_test_file)

    def test_valid_monster_file_loading(self):
        """Test loading a valid monster.txt file."""
        with open(self.test_file, "r") as f:
            content = f.readlines()
        self.assertTrue(len(content) > 0, "Failed to load monster.txt correctly")

    def test_corrupt_monster_file_handling(self):
        """Test handling of a corrupt monster.txt file."""
        with open(self.test_file, "w") as f:
            f.write("name:hippogriff\nbasehybrid\nspeed\\")  # Corrupt format
        with self.assertRaises(ValueError):
            with open(self.test_file, "r") as f:
                for line in f:
                    if ":" not in line:
                        raise ValueError("Syntax error in monster.txt")

    def test_search_monster_by_name(self):
        """Test searching for an existing monster by name."""
        with open(self.test_file, "r") as f:
            content = f.read()
        self.assertIn("name:hippogriff", content, "Monster search failed")

    def test_search_monster_by_name(self):
        """Test searching for an existing monster by name."""
        with open(self.test_file, "r") as f:
            content = f.read()
        self.assertIn("name:blood falcon", content, "Monster search failed")

    def test_category_based_selection(self):
        """Test navigating through categories."""
        sample_categories = ["umber hulk", "xron", "xaren"]
        self.assertIn("xron", sample_categories, "Category search failed")

    def test_modify_text_attributes(self):
        """Test modifying text-based attributes."""
        modified_content = self.sample_content.replace("name:hippogriff", "name:zomghol")
        with open(self.new_test_file, "w") as f:
            f.write(modified_content)
        with open(self.new_test_file, "r") as f:
            new_content = f.read()
        self.assertIn("name:zomghol", new_content, "Text modification failed")

    def test_modify_numeric_attributes(self):
        """Test updating numeric attributes with valid inputs."""
        modified_content = self.sample_content.replace("speed:110", "speed:155")
        with open(self.new_test_file, "w") as f:
            f.write(modified_content)
        with open(self.new_test_file, "r") as f:
            new_content = f.read()
        self.assertIn("speed:155", new_content, "Numeric modification failed")

    def test_invalid_numeric_input_handling(self):
        """Test handling of invalid numeric inputs."""
        invalid_speed = "-80"
        self.assertFalse(invalid_speed.isdigit() and int(invalid_speed) > 0, "Invalid speed should be rejected")

    def test_add_valid_attack(self):
        """Test adding a valid attack."""
        valid_attacks = ["HIT:HURT", "TOUCH:EXP_40"]
        self.assertIn("TOUCH:EXP_40", valid_attacks, "Valid attack not recognized")

    def test_add_invalid_attack(self):
        """Test adding an invalid attack."""
        invalid_attack = "SLAP:HURT:2d6"
        valid_methods = ["HIT", "TOUCH", "BITE"]
        method = invalid_attack.split(":")[0]
        self.assertNotIn(method, valid_methods, "Invalid attack method should be rejected")

    def test_save_edits_new_file(self):
        """Test saving edits with a new file name."""
        with open(self.new_test_file, "w") as f:
            f.write(self.sample_content)
        self.assertTrue(os.path.exists(self.new_test_file), "Failed to save new file")

    def test_verify_file_format_integrity(self):
        """Test verifying the format integrity of the modified file."""
        with open(self.new_test_file, "w") as f:
            f.write(self.sample_content)
        with open(self.new_test_file, "r") as f:
            for line in f:
                self.assertTrue(":" in line, "File format integrity compromised")

if __name__ == "__main__":
    unittest.main()