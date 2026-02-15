def count_words(string):
    words = {}
    for w in string.split():
        clean = ''.join(c.lower() for c in w if c.isalpha())
        if clean:
            words[clean] = words.get(clean, 0) + 1
    return words

print(count_words("A man, a plan, a canal -- Panama"))
print(count_words("Doo bee doo bee doo"))