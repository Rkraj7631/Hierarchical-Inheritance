class Person:
    def __init__(self):
        self.person=input("Enter Your Name : ")

    def show(self):
        print("person Name ", self.person)

class Student(Person):
    def __init__(self):
        super().__init__()
        self.roll=int(input("Enter your Roll No. : "))
        self.marks=int(input("Enter your Marks : "))
    def show(self):
        print("Role:Student")
        super().show()
        print("Roll No. : ",self.roll)
        print("Total Marks : ",self.marks)

class Employee(Person):
    def __init__(self):
        super().__init__()
        self.id=input("Enter your Emp.id : ")
        self.salary=int(input("Enter your salary : "))        

    def show(self):
        print("Role : Employee")
        super().show()
        print("Emp. id : ", self.id)
        print("Salary : ",self.salary)

e=Employee()
e.show()
s=Student()
s.show()
