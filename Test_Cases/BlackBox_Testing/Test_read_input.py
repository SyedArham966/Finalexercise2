# TestReadMazeFromFile.py

import unittest
import os
from read_input import read_maze_from_file

class TestReadMazeFromFile(unittest.TestCase):

    def test_read_maze_from_file(self):
        """Test reading a maze from a file."""
        # Define the maze content to write to the file
        maze_content = "+-+\n| |\n+-+"
        expected_output = [
            "+-+",
            "| |",
            "+-+"
        ]

        # Create a temporary file with the maze content
        temp_file_path = 'temp_maze.txt'
        with open(temp_file_path, 'w') as f:
            f.write(maze_content)

        try:
            # Call the function
            result = read_maze_from_file(temp_file_path)

            # Display input and outputs
            print("\n--- Test: Read Maze from File ---")
            print("Maze Content Written to File:")
            print(maze_content)
            print("\nExpected Output:")
            print("\n".join(expected_output))
            print("\nActual Output:")
            print("\n".join(result))

            # Perform the assertion
            self.assertEqual(result, expected_output)
        finally:
            # Clean up the temporary file
            os.remove(temp_file_path)

if __name__ == "__main__":
    unittest.main()
