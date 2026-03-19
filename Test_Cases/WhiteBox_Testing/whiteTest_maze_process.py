# whiteTest_maze_process.py

import unittest
from maze_processor import process_maze

class TestMazeProcessor(unittest.TestCase):

    def test_isolated_cell(self):
        """Test processing for a 1x1 grid (isolated cell case)."""
        grid = ["+"]
        expected_output = ["+"]
        actual_output = process_maze(grid)

        print("\n--- Test: Isolated Cell ---")
        print("Input Grid:")
        print("\n".join(grid))
        print("\nExpected Output:")
        print("\n".join(expected_output))
        print("\nActual Output:")
        print("\n".join(actual_output))

        self.assertEqual(actual_output, expected_output)

    def test_simple_maze_borders(self):
        """Test a grid with simple borders only."""
        grid = [
            "+-+",
            "| |",
            "+-+"
        ]
        expected_output = [
            "┌─┐",
            "│ │",
            "└─┘"
        ]
        actual_output = process_maze(grid)

        print("\n--- Test: Simple Maze Borders ---")
        print("Input Grid:")
        print("\n".join(grid))
        print("\nExpected Output:")
        print("\n".join(expected_output))
        print("\nActual Output:")
        print("\n".join(actual_output))

        self.assertEqual(actual_output, expected_output)

    def test_mixed_characters(self):
        """Test a grid with both maze elements and non-maze characters."""
        grid = [
            "+-+",
            "|A|",
            "+-+"
        ]
        expected_output = [
            "┌─┐",
            "│A│",
            "└─┘"
        ]
        actual_output = process_maze(grid)

        print("\n--- Test: Mixed Characters ---")
        print("Input Grid:")
        print("\n".join(grid))
        print("\nExpected Output:")
        print("\n".join(expected_output))
        print("\nActual Output:")
        print("\n".join(actual_output))

        self.assertEqual(actual_output, expected_output)

    def test_complex_maze_with_connections(self):
        """Test a more complex grid with connected cells."""
        grid = [
            "+-+-+",
            "| | |",
            "+-+-+",
            "| | |",
            "+-+-+"
        ]
        expected_output = [
            "┌─┬─┐",
            "│ │ │",
            "├─ ─├",
            "│ │ │",
            "└─┴─┘"
        ]
        actual_output = process_maze(grid)

        print("\n--- Test: Complex Maze with Connections ---")
        print("Input Grid:")
        print("\n".join(grid))
        print("\nExpected Output:")
        print("\n".join(expected_output))
        print("\nActual Output:")
        print("\n".join(actual_output))

        self.assertEqual(actual_output, expected_output)

if __name__ == "__main__":
    unittest.main()
