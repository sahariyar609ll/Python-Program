class student:
    roll = ""
    gpa = ""

    def __init__(self,roll,gpa):
        self.roll = roll
        self.gpa = gpa

    def display(self):
        print(f"Roll : {self.roll} Gpa : {self.gpa}")
rahim = student(101,3.67)
# rahim.set_value(101,3.67)
rahim.display()
