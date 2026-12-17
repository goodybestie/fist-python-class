'''
Inheritance and composition

These are two important concepts in object-oriented programming.
They help us organize code and reuse existing classes.


A. Inheritance
Inheritance allows one class to receive attributes and methods from another class.

Think about employees in a company.

Different employees may share some information:
- Name.
- Email.
- Salary.
But some employees may have additional responsibilities.

Instead of repeating the same code in every class, we can create a parent class.

'''

# class Employee:
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary

#     def employee_details(self):
#         print(f"{self.name} makes {self.salary} in month")

# class Manager(Employee):
#     def manager(self):
#         print(f'{self.name} is the manager')

# class Developer(Employee):
#     def developer(self):
#         print(f"{self.name} writes code")

# employee1 = Manager('Eddidiong', 1000)
# employee2= Developer('Goodness', 2000) 

# #call the method
# employee1.manager()
# employee1.employee_details()

# employee2.developer()
# employee2.employee_details()

'''
Understanding super()
Sometimes a child class needs to add its own attributes while still using the parent's constructor.

That is where super() comes in.
'''

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def employee_details(self):
        print(f"{self.name} makes {self.salary} in month")


class Developer(Employee):
    def __init__(self, name, salary, programming_language):
        super().__init__(name, salary) #calls the parent constructor
        self.programmming_language= programming_language

    def developer(self):
        print(f"{self.name} writes code using {self.programmming_language} language")


employee2= Developer('Goodness', 2000, 'Python') 

#call the method


employee2.developer()
employee2.employee_details()


'''
. Composition
Composition means building a class using objects of other classes.

Think about a car.

A car has:
- An engine.
- Wheels.
- Seats.

Instead of making Car inherit from Engine, we can make a car contain an engine object.
'''

class Engine:

    def start(self):
        print('engine started')

class Car:

    def __init__(self):
        self.engine= Engine()

    def working(self):
        self.engine.start()
        print('car is ready to move')

my_car = Car()

my_car.working()


'''
Protecting your data: Rules your objects never break.
This topic is about making sure your objects do not enter invalid states.

Using validation
Validation means checking whether data meets certain conditions before accepting it.

Let's improve your bank account.
'''

class BankAccount:
    def __init__(self, name, balance=0):

       if balance < 0:
           raise ValueError('balance cannot be less than 0') #raise a negetive error
       self.name = name
       self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError(f'{amount} must be greater than 0 ')
        amount += self.balance
        print(f'{amount} deposited successfully.')
