from itertools import combinations


def pair_table(order, blocks):
    table = {}
    for block in blocks:
        assert len(set(block)) == 3 and all(0 <= point < order for point in block)
        for left, right in combinations(block, 2):
            pair = tuple(sorted((left, right)))
            assert pair not in table
            table[pair] = next(point for point in block if point not in pair)
    assert len(table) == order * (order - 1) // 2
    return table


def spread(table, points):
    return points | {table[pair] for pair in combinations(sorted(points), 2)}


def closure(table, seed):
    points = set(seed)
    while (following := spread(table, points)) != points:
        points = following
    return points


def trace(table, sources, counts, order):
    points = set()
    for turn, source in enumerate(sources, 1):
        assert source not in points
        following = spread(table, points) | {source}
        assert len(following) == counts[turn - 1]
        print(turn, source, ' '.join(map(str, sorted(following - points))), len(following))
        points = following
    assert points == set(range(order))


base_blocks = [(shift, (shift + middle) % 13, (shift + last) % 13)
               for middle, last in ((1, 4), (2, 7)) for shift in range(13)]
base = pair_table(13, base_blocks)
doubling_blocks = base_blocks + [(point, 26, 13 + point) for point in range(13)]
doubling_blocks += [(point, 13 + (point - step) % 13, 13 + (point + step) % 13)
                    for point in range(13) for step in range(1, 7)]
doubling = pair_table(27, doubling_blocks)
second_doubling_blocks = base_blocks + [(point, 13 + point, 26) for point in range(13)]
second_doubling_blocks += [(first + 13 * left, second + 13 * right, third + 13 * (left ^ right))
                           for first, second, third in base_blocks for left, right in ((1, 0), (0, 1), (1, 1))]
second_doubling = pair_table(27, second_doubling_blocks)
bose_blocks = [(3 * point, 3 * point + 1, 3 * point + 2) for point in range(13)]
bose_blocks += [(3 * left + layer, 3 * right + layer, 3 * third + (layer + 1) % 3)
                for (left, right), third in base.items() for layer in range(3)]
bose = pair_table(39, bose_blocks)
product_blocks = [(3 * point, 3 * point + 1, 3 * point + 2) for point in range(13)]
product_blocks += [(3 * first + left, 3 * second + right, 3 * third + (-left - right) % 3)
                   for first, second, third in base_blocks for left in range(3) for right in range(3)]
product = pair_table(39, product_blocks)
equality_blocks = [(shift, (shift + middle) % 25, (shift + last) % 25)
                   for middle, last in ((2, 24), (7, 21), (5, 17), (6, 15)) for shift in range(25)]
equality = pair_table(25, equality_blocks)
print('Order 13: round, source, newly burned points, cumulative count')
trace(base, (0, 1, 2, 3, 6), (1, 2, 4, 8, 13), 13)
print('Order 27 (doubling D1): round, source, newly burned points, cumulative count')
trace(doubling, (12, 25, 14, 1, 10, 20), (1, 2, 4, 7, 15, 27), 27)
print('Order 27 (doubling D2): round, source, newly burned points, cumulative count')
trace(second_doubling, (3, 20, 25, 22, 7, 11), (1, 2, 4, 8, 15, 27), 27)
print('Order 39 (Bose): round, source, newly burned points, cumulative count')
trace(bose, (0, 1, 3, 6, 4, 7), (1, 2, 4, 8, 17, 39), 39)
print('Order 39 (direct product): round, source, newly burned points, cumulative count')
trace(product, (20, 9, 27, 3, 2, 10), (1, 2, 4, 8, 23, 39), 39)
print('Order 25 (five-round equality): round, source, newly burned points, cumulative count')
trace(equality, (0, 24, 20, 5, 19), (1, 2, 4, 8, 25), 25)

for table, order, seed, label in ((base, 13, (0, 1, 2), 'Base'),
                                   (bose, 39, (0, 3, 6), 'Bose'),
                                   (product, 39, (0, 3, 7), 'Direct product')):
    assert all(len(closure(table, pair)) == 3 for pair in combinations(range(order), 2))
    counts = [len(seed)]
    points = set(seed)
    while (following := spread(table, points)) != points:
        points = following
        counts.append(len(points))
    assert len(points) == order
    print(f'{label}: lazy seed {seed}, closure sizes {counts}')
