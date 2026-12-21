poligon(4, angle = 45, rings = [(50, 50, 41, 39)], lines = [(0, 0, 100, 100)], name = "Shattered eye cube")
poligon(4, angle = 45, rings = [(50, 50, 51, 49), (0, 0, 51, 49), (0, 100, 51, 49), (100, 0, 51, 49), (100, 100, 51, 49)], name = "Coin cube")
poligon(4, angle = 45, rings = [(50, 50, 51, 49), (0, 0, 51, 49), (0, 100, 51, 49), (100, 0, 51, 49), (100, 100, 51, 49)], lines = [(0, 50, 100, 50), (50, 0, 50, 100)], name = "Coin cube 2x2x2")

points = star_points(n=5, center=(50, 50), R=50)
poligon(4, angle = 45, rings = [(50, 50, 53, 50)], lines = [(*points[i], *points[(i + 2) % len(points)]) for i in range(len(points))], name = "Pentacle cube")
