class BMI:
    def __init__(self, weight=70, height=1.75):
        self.w = weight
        self.h = height

    def calculate_bmi(self):
        bmi = self.w / (self.h ** 2)
        print(f"Your BMI is: {bmi:.2f}")
