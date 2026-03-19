def read_maze_from_file(file_path):
    """Reads a maze from a file and returns it as a list of strings."""
    with open(file_path, 'r') as f:
        return [line.rstrip('\n') for line in f]
