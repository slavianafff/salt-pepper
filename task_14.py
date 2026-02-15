class EvenNumbers:
    def __init__(self, n):
        try:
            self.n = int(n)
        except:
            self.n = 0
        self.i = 0

    def __iter__(self):
        self.i = 0
        return self

    def __next__(self):
        if self.i >= self.n:
            raise StopIteration
        val = self.i * 2
        self.i += 1
        return val

evens = EvenNumbers(5)
for num in evens:
    print(num)