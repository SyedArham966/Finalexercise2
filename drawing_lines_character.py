# All constraints needed to draw the lines between the cells in the grid are defined here.
HORIZONTAL = '─'
VERTICAL = '│'
TOP_LEFT = '┌'
TOP_RIGHT = '┐'
BOTTOM_LEFT = '└'
BOTTOM_RIGHT = '┘'
TEE_UP = '┴'
TEE_DOWN = '┬'
TEE_LEFT = '├'

# Corner lookup table for boundary conditions
CORNERS = {(0, 0): TOP_LEFT, (0, -1): TOP_RIGHT, (-1, 0): BOTTOM_LEFT, (-1, -1): BOTTOM_RIGHT}

def normalize_neighbor(cell, horizontal_char, vertical_char):
    """Normalize neighboring characters to box-drawing characters."""
    if cell in ['|', '+', vertical_char]:
        return VERTICAL
    elif cell in ['-', '+', horizontal_char]:
        return HORIZONTAL
    return cell

def drawing_lines_character(grid, x, y, rows, columns):
    # Check if it's a single cell or isolated cell with no neighbors
    if rows == 1 and columns == 1:
        return grid[x][y]
    
    # Existing corner detection
    if (x, y) in CORNERS:
        return CORNERS[(x, y)]
    
    # Normalize neighboring cells
    neighbors = [
        normalize_neighbor(grid[x - 1][y] if x > 0 else ' ', HORIZONTAL, VERTICAL),  # Above
        normalize_neighbor(grid[x][y + 1] if y < columns - 1 else ' ', HORIZONTAL, VERTICAL),  # Right
        normalize_neighbor(grid[x + 1][y] if x < rows - 1 else ' ', HORIZONTAL, VERTICAL),  # Below
        normalize_neighbor(grid[x][y - 1] if y > 0 else ' ', HORIZONTAL, VERTICAL)   # Left
    ]

    # Calculate bitmask using neighbors
    bitmask = sum(1 << i for i, neighbor in enumerate(neighbors) if neighbor in [VERTICAL, HORIZONTAL])

    # Map the bitmask to the appropriate line character
    box_drawing_chars = {
        0b0000: ' ', 0b0001: VERTICAL, 0b0010: HORIZONTAL, 0b0011: BOTTOM_LEFT,
        0b0100: VERTICAL, 0b0101: VERTICAL, 0b0110: TOP_LEFT, 0b0111: TEE_LEFT,
        0b1000: HORIZONTAL, 0b1001: BOTTOM_RIGHT, 0b1010: HORIZONTAL, 0b1011: TEE_UP,
        0b1100: TOP_RIGHT, 0b1101: TEE_LEFT, 0b1110: TEE_DOWN
    }
    
    return box_drawing_chars.get(bitmask, ' ')
