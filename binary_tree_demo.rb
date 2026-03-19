$LOAD_PATH << File.dirname(__FILE__)  # Adds the current directory to the load path

require "grid"
require "binary_tree"

grid = Grid.new(5, 10)
BinaryTree.on(grid)

puts grid
