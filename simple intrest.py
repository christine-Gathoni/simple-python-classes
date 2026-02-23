class Interest:
    def __init__(self, principal=10000, rate=10, time=2):
        self.p = principal
        self.r = rate
        self.t = time

    def calculate_interest(self):
        interest = (self.p * self.r * self.t) / 100
        print(f"Simple Interest: {interest}")


p = float(input("Principal: "))
r = float(input("Rate (%): "))
t = float(input("Time (years): "))
i = Interest(p, r, t)
i.calculate_interest()