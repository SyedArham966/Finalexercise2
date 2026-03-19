# run_maze.py

from read_input import read_maze_from_file
from maze_processor import process_maze  # Updated to import from maze_processor
from display_output import print_maze

if __name__ == "__main__":
    input_path = 'maze_output.txt'  # Replace with your input file path
    maze = read_maze_from_file(input_path)
    formatted_maze = process_maze(maze)
    print_maze(formatted_maze)
