for i in range(2, 11):
    squareGrid(i, skip = [(i, i)], name = f"{i**2 - 1} puzzle")
