def combine_anagrams(words):
    groups = {}
    for w in words:
        key = ''.join(sorted(w.lower()))
        groups.setdefault(key, []).append(w)
    return list(groups.values())

print(combine_anagrams(["cars", "for", "potatoes", "racs", "four", "scar", "creams", "scream"]))