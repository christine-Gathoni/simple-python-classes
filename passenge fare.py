class Transport:
    def __init__(self, passengers=15, fare=100):
        self.passengers = passengers
        self.fare = fare

    def calculate_total_fare(self):
        total = self.passengers * self.fare
        print(f"Total Fare Collected: {total}")


p = int(input("Number of passengers: "))
f = float(input("Fare per passenger: "))
bus = Transport(p, f)
bus.calculate_total_fare()