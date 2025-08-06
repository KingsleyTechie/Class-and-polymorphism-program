class Superhero:
    def __init__(self, name, power, origin):
        self.name = name
        self._power = power
        self.origin = origin

    def introduce(self):
        print("I am", self.name + ", a superhero in", self.origin + ", and I wield the power of", self._power + "!")

    def use_power(self):
        print(self.name, "activates", self._power + "!")


class PythonSuperhero(Superhero):
    def __init__(self, name, origin, tools):
        super().__init__(name, "Python Programming", origin)
        self.tools = tools

    def use_power(self):
        print(self.name, "writes flawless Python code using", ", ".join(self.tools) + "!")


# Create the Kingstechie hero
kingstechie = PythonSuperhero("Kingstechie", "Codeverse", ["VS Code", "GitHub", "Terminal"])

# Call methods
kingstechie.introduce()
kingstechie.use_power()