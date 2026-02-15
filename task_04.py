def sort_list(lst):
    if not lst:
        return []
    mn = min(lst)
    mx = max(lst)
    if mn == mx:
        return lst + [mn]
    new_lst = []
    for x in lst:
        if x == mn:
            new_lst.append(mx)
        elif x == mx:
            new_lst.append(mn)
        else:
            new_lst.append(x)
    new_lst.append(mn)
    return new_lst

print(sort_list([]))
print(sort_list([2, 4, 6, 8]))
print(sort_list([1]))
print(sort_list([1, 2, 1, 3]))