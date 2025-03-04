import unittest
from unittest.mock import patch, MagicMock
# from your_project import MonsterFileEditor  # Replace with the actual path to your editor module
from mfe_include.editor import MonsterFileEditor

class TestMonsterFileEditor(unittest.TestCase):

    def setUp(self):
        self.gamedata_path = r"C:\Users\shiva\OneDrive\Desktop\SE\MFE\MFE-Editor-main"
        # self.editor = MonsterFileEditor()  # Initialize the editor
        self.editor = MonsterFileEditor(self.gamedata_path)
        self.monster = MagicMock()  # Create a mock monster object
        self.monster.speed = 10  # Default speed for the mock monster

    def get_valid_int_input(self, prompt, default_value):
        """Helper function to ensure valid integer input."""
        while True:
            user_input = input(prompt).strip()
            if user_input == '':
                return default_value
            if user_input.isdigit():
                return int(user_input)
            print("Invalid input. Please enter a valid number.")

    @patch('builtins.input')
    def test_edit_monster_attributes(self, mock_input):
        """Test editing monster attributes."""
        # Mock input for the test
        mock_input.side_effect = ['15']  # Change speed to 15

        # Call the method to edit monster attributes
        self.editor.edit_monster_attributes(self.monster, None)

        # Assert that the monster's speed was updated
        self.assertEqual(self.monster.speed, 15)

    @patch('builtins.input')
    def test_edit_monsters(self, mock_input):
        """Test editing multiple monsters."""
        mock_input.side_effect = ['black falcon', 'New Name', '20', 'q']  # Simulate editing Monster1

        monsters = [self.monster]  # List of monsters to edit
        self.editor.edit_monsters(monsters, None)

        # Ensure that the monster's name was updated
        self.assertEqual(self.monster.name, 'New Name')
        self.assertEqual(self.monster.speed, 20)

    # @patch('builtins.input')
    # def test_replace_monster_file(self, mock_input):
    #     """Test replacing a monster file."""
    #     mock_input.side_effect = ['Monster1', 'New File Path']  # Simulate input for replacing file

    #     monsters = [self.monster]  # List of monsters to replace
    #     self.editor.replace_monster_file(monsters, None)

    #     # Assert that the method to replace the monster file was called
    #     self.assertTrue(self.editor.replace_monster_file_called)

    @patch('builtins.print')
    # def test_edit_monsters_exit(self, mock_print):
    #     """Test editing monsters and handling exit condition."""
    #     mock_input.side_effect = ['q']  # Simulate quitting without editing any monsters

    #     monsters = [self.monster]  # List of monsters
    #     self.editor.edit_monsters(monsters, None)

    #     # Ensure that the print statement for not replacing the file was called
    #     mock_print.assert_any_call("Original monster.txt not replaced.")

    @patch('builtins.print')
    def test_list_monsters(self, mock_print):
        """Test listing monsters."""
        monsters = [self.monster]  # List of monsters
        self.editor.list_monsters(monsters)

        # Ensure that the monster list is printed correctly
        mock_print.assert_any_call("1. Monster1")

    @patch('builtins.print')
    def test_view_monster_attributes(self, mock_print):
        """Test viewing monster attributes."""
        self.monster.name = "black falcon"
        self.monster.speed = 10  # Set other attributes as needed

        monsters = [self.monster]
        self.editor.view_monster_attributes(self.monster)

        # Ensure that the monster's name and speed are printed correctly
        mock_print.assert_any_call("Name: black falcon")
        mock_print.assert_any_call("Speed: 10")

if __name__ == "__main__":
    unittest.main()
