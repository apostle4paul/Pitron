class Animal:
    def __init__(self, name, species, sound):
        self.name = name
        self.species = species
        self.sound = sound

    def makeSound(self):
        return f"{self.name} which is the species of {self.species} sounds {self.sound}"

a = Animal('cat', 'tiger', 'meow')
print(a.makeSound())

b=Animal("dove", "bird", "kuak")
print(b.makeSound())

