#1
class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(f"{self.width} × {self.height}: площа = {self.area()}, периметр = {self.perimeter()}")


r1 = Rectangle(5, 3)
r2 = Rectangle(10, 4)

r1.info()
r2.info()


#2
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"


student = Student("Ivan Petrenko")
student.add_grade(10)
student.add_grade(12)
student.add_grade(15)
student.add_grade(9)
print(student)

student2 = Student("Anna")
print(student2)
student2.add_grade(11)
print(student2)

#3
class Student:
    def __init__(self, name):
        self.name = name
        self.grades = []

    def add_grade(self, grade):
        if 1 <= grade <= 12:
            self.grades.append(grade)

    def average(self):
        if not self.grades:
            return 0
        return sum(self.grades) / len(self.grades)

    def __str__(self):
        return f"{self.name}: {self.grades}, середній = {self.average():.2f}"

students = [
    Student("Anna"),
    Student("Ivan"),
    Student("Olha"),
    Student("Taras"),
    Student("Max")
]

grades = [
    [10, 11, 11],
    [9, 10],
    [12, 11, 11],
    [8, 10, 9],
    [11, 12, 11]
]

for i in range(len(students)):
    for grade in grades[i]:
        students[i].add_grade(grade)

for student in students:
    print(f"{student.name} - {student.average():.2f}")

best = 0
for student in students:
    if student.average() > best:
        best = student.average()

print("найкращий результат:")
for student in students:
    if student.average() == best:
        print(f"{student.name} - {student.average():.2f}")

#4
class BankAccount:
    def __init__(self, owner, balance):
        self.owner = owner
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            print("некоректна сума")
        else:
            self.balance += amount

    def withdraw(self, amount):
        if amount <= 0:
            print("некоректна сума")
        elif amount > self.balance:
            print("недостатньо коштів")
        else:
            self.balance -= amount

    def info(self):
        print(f"{self.owner}: баланс {self.balance}")


account1 = BankAccount("Ivan", 1000)
account2 = BankAccount("Olha", 700)

account1.deposit(500)
account1.withdraw(300)
account1.withdraw(2000)
account1.deposit(0)
account1.deposit(-100)
account1.withdraw(0)
account1.withdraw(-100)

account2.withdraw(200)
account2.deposit(100)
account2.deposit(-50)
account2.withdraw(0)
account2.withdraw(1000)

account1.info()
account2.info()

