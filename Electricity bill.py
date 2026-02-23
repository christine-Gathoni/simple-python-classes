class ElectricityBill:
    def __init__(self, units=200, cost=25):
        self.units = units
        self.cost = cost

    def calculate_bill(self):
        total = self.units * self.cost
        print(f"Total Electricity Bill: {total}")


u = float(input("Units consumed: "))
c = float(input("Cost per unit: "))
bill = ElectricityBill(u, c)
bill.calculate_bill()