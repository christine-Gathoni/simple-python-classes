class Employee:
    def __init__(self, hours_worked=40, hourly_rate=500):
        self.hours_worked = hours_worked
        self.hourly_rate = hourly_rate


    def calculate_salary(self):
        salary = self.hours_worked * self.hourly_rate
        print(f"Total Salary: {salary}")


h = float(input("Enter hours worked: "))
r = float(input("Enter hourly rate: "))
emp = Employee(h, r)
emp.calculate_salary()