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

class JellyBean(Dessert):
    def __init__(self, name=None, calories=None, flavor=None):
        super().__init__(name, calories)
        self.flavor = flavor

    def is_delicious(self):
        if self.flavor == "black licorice":
            return False
        return True

jb = JellyBean("Jelly", 150, "black licorice")
print(jb.is_delicious())
jb.flavor = "strawberry"
print(jb.is_delicious())