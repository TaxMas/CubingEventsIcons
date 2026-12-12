squareGrid(3, skip = [(2, 2)], name = "3x3x3 void")

squareGrid(5, skip = [(1, 1), (1, 2), (2, 1), (2, 2), (4, 4), (4, 5), (5, 4), (5, 5)],
           name = "3x3x3 siamese A", spacing = 5/3)

squareGrid(5, 4, skip = [(1, 1), (2, 1), (4, 4), (5, 4)],
           name = "3x3x3 siamese B", spacing = 5/3)

squareGrid(4, 5, skip = [(1, 1), (1, 2), (4, 4), (4, 5)],
           name = "3x3x3 siamese B'", spacing = 5/3)

squareGrid(4, skip = [(1, 1), (4, 4)],
           name = "3x3x3 siamese C", spacing = 5/3)
