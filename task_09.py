def connect_dicts(dict1, dict2):
    sum1 = sum(v for v in dict1.values() if isinstance(v, (int, float)))
    sum2 = sum(v for v in dict2.values() if isinstance(v, (int, float)))
    if sum1 > sum2:
        base = dict1
        other = dict2
    else:
        base = dict2
        other = dict1
    merged = {}
    for k, v in base.items():
        if v >= 10:
            merged[k] = v
    for k, v in other.items():
        if v >= 10 and k not in merged:
            merged[k] = v
    sorted_items = sorted(merged.items(), key=lambda item: item[1])
    return dict(sorted_items)

print(connect_dicts({ "a": 2, "b": 12 }, { "c": 11, "e": 5 }))
print(connect_dicts({ "a": 13, "b": 9, "d": 11 }, { "c": 12, "a": 15 }))
print(connect_dicts({ "a": 14, "b": 12 }, { "c": 11, "a": 15 }))