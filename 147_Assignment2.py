# Bank Account Management
#Question: Create a class BankAccount with account number, account holder name and balance.
#Implement deposit, withdrawal and balance enquiry methods using objects.
class BankAccount:
    def __init__(self, acc_no, name, balance):
        self.acc_no = acc_no
        self.name = name
        self.balance = balance

    def deposit(self, amount):
        self.balance = self.balance + amount
        print("Amount deposited:", amount)

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance = self.balance - amount
            print("Amount withdrawn:", amount)
        else:
            print("Insufficient balance")

    def enquiry(self):
        print("Account Number:", self.acc_no)
        print("Account Holder:", self.name)
        print("Balance:", self.balance)


b1 = BankAccount(101, "Nidhi", 5000)

b1.deposit(2000)
b1.withdraw(1000)
b1.enquiry()


# Student Information System
# Question: Create a class Student with a constructor to initialize student details. Create multiple objects and display their information. Also demonstrate the use of a destructor.
class Student:
    def __init__(self, roll, name, marks):
        self.roll = roll
        self.name = name
        self.marks = marks

    def display(self):
        print("Roll No:", self.roll)
        print("Name:", self.name)
        print("Marks:", self.marks)

    def __del__(self):
        print("Destructor called")


s1 = Student(1, "Nidhi", 85)
s2 = Student(2, "Priya", 90)

s1.display()
s2.display()

del s1
del s2


# Employee Salary System (Inheritance and Method Overriding)
# Question: Create a base class Employee and derived classes Manager and Developer.
# Demonstrate inheritance and method overriding to calculate salaries.
class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def calculate_salary(self):
        return self.salary


class Manager(Employee):
    def calculate_salary(self):
        return self.salary + 10000


class Developer(Employee):
    def calculate_salary(self):
        return self.salary + 5000


m1 = Manager("Nidhi", 30000)
d1 = Developer("Gayatri", 25000)

print("Manager Name:", m1.name)
print("Manager Salary:", m1.calculate_salary())

print("Developer Name:", d1.name)
print("Developer Salary:", d1.calculate_salary())


# College Management System
# Question: Create a class Student with class variables, instance variables, static methods and class methods to manage student information and
# display the total number of students.

class Student:
    college = "DY Patil"
    count = 0

    def __init__(self, name, roll):
        self.name = name
        self.roll = roll
        Student.count = Student.count + 1

    def display(self):
        print("Name:", self.name)
        print("Roll No:", self.roll)
        print("College:", Student.college)

    @classmethod
    def total_students(cls):
        print("Total Students:", cls.count)

    @staticmethod
    def message():
        print("Welcome to College")


s1 = Student("Nidhi", 101)
s2 = Student("Gayatri", 102)

s1.display()
s2.display()

Student.total_students()
Student.message()


# Multithreading Application
# Question: Write a Python program to create multiple threads to perform different tasks, such as downloading files or processing student records.
# Demonstrate thread synchronization to avoid conflicts while accessing shared data.


import threading

count = 0
lock = threading.Lock()

def task(name):
    global count

    for i in range(3):
        with lock:
            count = count + 1
            print(name, "is working")

def main():
    t1 = threading.Thread(target=task, args=("Thread 1",))
    t2 = threading.Thread(target=task, args=("Thread 2",))

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    print("Total Count:", count)

main()
