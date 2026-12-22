a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [extend(a, 0, b, 100), extend(0, b, 100, a)], name = "Square-0")

a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [extend(a, 0, b, 100), extend(b, 0, a, 100), extend(0, a, 100, b), extend(0, b, 100, a)], name = "Square-1")

a = 50*(math.sqrt(3) - 1)
b = 50*(3 - math.sqrt(3))
poligon(4, angle = 45, lines = [extend(a, 0, b, 100), extend(b, 0, a, 100), extend(0, a, 100, b), extend(0, b, 100, a), extend(0, 0, 100, 100), extend(0, 100, 100, 0)], name = "Square-2")
