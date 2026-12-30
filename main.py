from itertools import combinations

def is_square(pts):
    d = sorted((a[0] - b[0])**2 + (a[1] - b[1])**2 for a, b in combinations(pts, 2))
    return d[0] > 0 and d[0] == d[1] == d[2] == d[3] and d[4] == d[5]

pts = [(20, 10), (10, 20), (20, 20), (10, 10)]
print(is_square(pts))
