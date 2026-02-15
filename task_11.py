class Dessert:
    def __init__(self, name=None, calories=None):
        self.name = name
        self.calories = calories

    def is_healthy(self):
        if self.calories is not None and self.calories < 200:
            return True
        return False

    def is_delicious(self):
        return True

d = Dessert("Cake", 300)
print(d.name, d.calories)
print(d.is_healthy())
print(d.is_delicious())