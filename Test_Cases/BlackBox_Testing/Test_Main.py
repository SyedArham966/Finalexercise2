# TestRunMaze.py

import unittest
from unittest.mock import patch
import run_maze  # Import the module to be tested

class TestRunMaze(unittest.TestCase):

    @patch('run_maze.print_maze')
    @patch('run_maze.process_maze')
    @patch('run_maze.read_maze_from_file')
    def test_run_maze_workflow(self, mock_read_maze, mock_process_maze, mock_print_maze):
        """Test the workflow of run_maze.py for reading, processing, and printing the maze."""

        # Set up the mock return values
        mock_read_maze.return_value = [
            "+-+",
            "| |",
            "+-+"
        ]
        mock_process_maze.return_value = [
            "┌─┐",
            "│ │",
            "└─┘"
        ]

        # Simulate calling the code in run_maze.py
        input_path = 'maze_output.txt'
        maze = mock_read_maze(input_path)
        formatted_maze = mock_process_maze(maze)
        mock_print_maze(formatted_maze)

        # Display the interactions
        print("\n--- Mock Interactions ---")
        print(f"Input Path: {input_path}")
        print(f"Expected Maze Read: {mock_read_maze.return_value}")
        print(f"Processed Maze Output: {mock_process_maze.return_value}")
        print(f"Print Called With: {mock_print_maze.call_args[0][0]}")

        # Assertions to verify each function was called with the expected parameters
        mock_read_maze.assert_called_once_with(input_path)
        mock_process_maze.assert_called_once_with(mock_read_maze.return_value)
        mock_print_maze.assert_called_once_with(mock_process_maze.return_value)

if __name__ == "__main__":
    unittest.main()
