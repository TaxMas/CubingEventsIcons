a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [(a, 0, b, 100), (0, b, 100, a)], name = "Square-0")

a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [(a, 0, b, 100), (b, 0, a, 100), (0, a, 100, b), (0, b, 100, a)], name = "Square-1")

a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [(a, 0, b, 100), (b, 0, a, 100), (0, a, 100, b), (0, b, 100, a), (0, 0, 100, 100), (0, 100, 100, 0)], name = "Square-2")
