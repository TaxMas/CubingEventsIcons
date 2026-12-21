squareGrid(4, bandages = [(1, 2), (1, 5), (3, 4, 7, 8), (9, 10, 13, 14), (12, 16), (15, 16)], name = "Puppet cube 1")
squareGrid(4, bandages = [(1, 2), (1, 5), (9, 10, 13, 14), (12, 16), (15, 16)], name = "Puppet cube 2")

d = math.sqrt(2 * 25**2)
poligon(4, angle = 45, lines = [(50, 0, 0, 50), (0, 50, 50, 100), (50, 100, 100, 50), (100, 50, 50, 0)],
        arcs = [(25, 25, d+1, d-1, -90, 180), (25, 75, d+1, d-1, -180, 90), (75, 75, d+1, d-1, -270, 0), (75, 25, d+1, d-1, 0, 270)], name = "Maple leaf skewb")

poligon(4, angle = 45, rings = [(120, -20, 86, 84), (100, 130, 111, 109), (-30, 0, 111, 109), (-20, 120, 41, 39)], name = "Curvy windmill cube")
