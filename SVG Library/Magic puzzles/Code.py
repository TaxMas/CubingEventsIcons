squareGrid(2, name = f"Baby Magic", spacing = 12)

squareGrid(3, skip = [(1, 1)], name = f"Magic", spacing = 10)

squareGrid(4, skip = [(1, 1), (1, 2), (2, 1), (4, 4)],
           name = f"Master Magic", spacing = 8)

squareGrid(5, skip = [(1, 1), (1, 2), (1, 3), (2, 1), (2, 2), (3, 1),
                      (4, 5), (5, 4), (5, 5)],
           name = f"Professor Magic", spacing = 6)

squareGrid(6, skip = [(1, 1), (1, 2), (1, 3), (1, 4), (2, 1), (2, 2), (2, 3), (3, 1), (3, 2), (4, 1),
                      (4, 6), (5, 5), (5, 6), (6, 4), (6, 5), (6, 6)],
           name = f"Elite Magic", spacing = 4)

squareGrid(7, skip = [(1, 1), (1, 2), (1, 3), (1, 4), (1, 5), (2, 1), (2, 2), (2, 3), (2, 4),
                      (3, 1), (3, 2), (3, 3), (4, 1), (4, 2), (5, 1),
                      (4, 7), (5, 6), (5, 7), (6, 5), (6, 6), (6, 7),
                      (7, 4), (7, 5), (7, 6), (7, 7)],
           name = f"Royal Magic", spacing = 3)
