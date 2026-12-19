# Name: Rashmaan Kaur Dhimaan
# Roll Number: RU-25-11132
# Unit: 3
# Question: 3.2
class Employee:
    def __init__(self, emp_id, name, department, base_salary):
        self.emp_id, self.name, self.department, self.base_salary = emp_id, name, department, base_salary
    def calculate_salary(self): return self.base_salary
    def display_info(self):
        print(self.emp_id, self.name, self.department, self.calculate_salary())
class FullTimeEmployee(Employee):
    def __init__(self, *args, hra, da, bonus):
        super().__init__(*args)
        self.hra, self.da, self.bonus = hra, da, bonus
    def calculate_salary(self): return self.base_salary+self.hra+self.da+self.bonus
class PartTimeEmployee(Employee):
    def __init__(self, *args, hours):
        super().__init__(*args)
        self.hours = hours
    def calculate_salary(self): return self.base_salary*self.hours
class Intern(Employee):
    def __init__(self, *args, attendance):
        super().__init__(*args)
        self.attendance = attendance
    def calculate_salary(self): return self.base_salary*self.attendance
staff = [FullTimeEmployee(1,'A','IT',30000,hra=3000,da=1000,bonus=2000),
         PartTimeEmployee(2,'B','HR',200,hours=80), Intern(3,'C','IT',10000,attendance=0.9)]
for e in staff: e.display_info()
print('Total expenditure:', sum(e.calculate_salary() for e in staff))
