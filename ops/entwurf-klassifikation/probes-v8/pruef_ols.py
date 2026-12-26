import random
random.seed(7)
bad = 0
for _ in range(500):
    n = random.randint(3, 40)
    x = [random.uniform(-50, 50) for _ in range(n)]
    y = [random.uniform(-5, 5) + 2 * v + random.gauss(0, 20) for v in x]
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((v - mx) ** 2 for v in x)
    b1 = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    b0 = my - b1 * mx
    rss = lambda c0, c1: sum((b - c0 - c1 * a) ** 2 for a, b in zip(x, y))
    res = [b - b0 - b1 * a for a, b in zip(x, y)]
    ok = abs(sum(res)) < 1e-6 and abs(sum(r * a for r, a in zip(res, x))) < 1e-4
    for _ in range(50):
        d0, d1 = random.uniform(-1, 1), random.uniform(-.1, .1)
        c0, c1 = b0 + d0, b1 + d1
        extra = sum((d0 + d1 * a) ** 2 for a in x)
        ok &= rss(c0, c1) >= rss(b0, b1) - 1e-6
        ok &= abs(rss(c0, c1) - rss(b0, b1) - extra) < 1e-5 * max(1, extra)
    bad += not ok
print("Abweichungen bei 500 Zufallsdatensätzen:", bad)
