def max_odd(arr):
    odds = []
    for x in arr:
        if isinstance(x, (int, float)) and x == int(x):
            if int(x) % 2 != 0:
                odds.append(int(x))
    return max(odds) if odds else None

print(max_odd([1, 2, 3, 4, 4]))
print(max_odd([21.0, 2, 3, 4, 4]))
print(max_odd(['ololo', 2, 3, 4, [1, 2], None]))
print(max_odd(['ololo', 'fufufu']))
print(max_odd([2, 2, 4]))