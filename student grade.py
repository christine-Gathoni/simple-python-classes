class Student:
    def __init__(self, s1=70, s2=65, s3=80):
        self.marks = [s1, s2, s3]

    def calculate_grade(self):
        avg = sum(self.marks) / len(self.marks)
        
        if avg >= 70: grade = 'A'
        elif avg >= 60: grade = 'B'
        elif avg >= 50: grade = 'C'
        elif avg >= 40: grade = 'D'
        else: grade = 'E'
        
        print(f"Average: {avg:.2f}, Grade: {grade}")


m1 = int(input("Subject 1: "))
m2 = int(input("Subject 2: "))
m3 = int(input("Subject 3: "))
stu = Student(m1, m2, m3)
stu.calculate_grade()