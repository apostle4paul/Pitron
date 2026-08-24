# %%
class car:
    def __init__(self, name, productionYear):
        self.name=name
        self.productionYear=productionYear

    def carType(self):
        return f"{self.name} is manufactured at year {self.productionYear}"

a=car("toyota44", 2016)
print(a.carType())
