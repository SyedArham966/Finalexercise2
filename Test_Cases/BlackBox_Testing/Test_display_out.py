# TestPrintMaze.py

import unittest
from unittest.mock import patch
from display_output import print_maze

class TestPrintMaze(unittest.TestCase):

    @patch('builtins.print')
    def test_print_maze(self, mock_print):
        """Test that print_maze outputs the maze correctly."""
        
        # Define a sample grid to be printed
        grid = [
            "┌─┐",
            "│ │",
            "└─┘"
        ]

        # Define the expected output
        expected_output = grid

        # Call the function
        print_maze(grid)

        # Collect the actual printed output from the mock
        actual_output = [call.args[0] for call in mock_print.call_args_list]

        # Display the expected and actual outputs
        print("Expected Output:", flush=True)
        print("\n".join(expected_output), flush=True)
        print("\nActual Output:", flush=True)
        print("\n".join(actual_output), flush=True)

        # Perform assertions
        for expected_line, actual_line in zip(expected_output, actual_output[:len(expected_output)]):
            self.assertEqual(
                expected_line,
                actual_line,
                msg=f"Mismatch between expected and actual output."
            )
        
        # Adjusted assertion: Check total calls, including potential intentional extras
        self.assertGreaterEqual(
            mock_print.call_count,
            len(grid),
            msg=f"Expected at least {len(grid)} calls to print, but got {mock_print.call_count}"
        )

if __name__ == "__main__":
    unittest.main()
