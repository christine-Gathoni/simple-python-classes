class Density:
    def __init__(self, mass=20, volume=5):
        self.mass = mass
        self.volume = volume

    def calculate_density(self):
        density = self.mass / self.volume
        print(f"Density: {density} kg/m³")


d1 = Density()
d1.calculate_density()


m = float(input("Enter mass (kg): "))
v = float(input("Enter volume (m³): "))
d2 = Density(m, v)
d2.calculate_density()
