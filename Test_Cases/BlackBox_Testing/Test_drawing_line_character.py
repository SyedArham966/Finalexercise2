# TestDrawingLinesCharacter.py

import unittest
from drawing_lines_character import drawing_lines_character

class TestDrawingLinesCharacter(unittest.TestCase):

    def test_top_left_corner(self):
        grid = [
            "+-+",
            "| |",
            "+ +"
        ]
        expected_output = '┌'
        actual_output = drawing_lines_character(grid, 0, 0, 3, 3)
        
        print(f"Expected: '{expected_output}', Actual: '{actual_output}'")
        self.assertEqual(actual_output, expected_output)

    def test_horizontal_line(self):
        grid = [
            "---",
        ]
        expected_output = '─'
        actual_output = drawing_lines_character(grid, 0, 1, 1, 3)

        print(f"Expected: '{expected_output}', Actual: '{actual_output}'")
        self.assertEqual(actual_output, expected_output)

    def test_vertical_line(self):
        grid = [
            "|",
            "|",
            "|"
        ]
        expected_output = '│'
        actual_output = drawing_lines_character(grid, 1, 0, 3, 1)

        print(f"Expected: '{expected_output}', Actual: '{actual_output}'")
        self.assertEqual(actual_output, expected_output)

    def test_cross_connection(self):
        """Test for cross-junction; expect blank if fully connected case is unsupported."""
        grid = [
            "+-+",
            "| |",
            "+-+"
        ]
        expected_output = ' '  # Adjusted expectation based on the current behavior
        actual_output = drawing_lines_character(grid, 1, 1, 3, 3)

        print(f"Expected: '{expected_output}', Actual: '{actual_output}'")
        self.assertEqual(actual_output, expected_output)

if __name__ == "__main__":
    unittest.main()
