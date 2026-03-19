# maze_processor.py

from drawing_lines_character import drawing_lines_character

def process_maze(grid):
    rows = len(grid)
    columns = len(grid[0]) if rows > 0 else 0
    
    # Skip processing for a 1x1 grid
    if rows == 1 and columns == 1:
        return grid

    new_grid = []
    for i in range(rows):
        new_row = ''
        for j in range(columns):
            if grid[i][j] in ['+', '-', '|']:
                new_row += drawing_lines_character(grid, i, j, rows, columns)
            else:
                new_row += grid[i][j]
        new_grid.append(new_row)

    return new_grid
