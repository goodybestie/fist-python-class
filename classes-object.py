'''
Classes and Objects
Object-Oriented Programming(OOP) is a programming paradigm that uses 'objects' to design applications
and computer programs. OOP allows for modeling real-world scenarios classes and objects. This lesson covers the basics of creating
classes and objects, including instance variables and methods.
'''
#A class is a blue print for creating objects. Attributes, methods

class Car:   #enitity
    pass

spider=Car()
# print(type(spider))
# spider.window=4
# print(spider.window)
spider.doors=4
# print(spider.windows)
# print(dir(spider))

#instance variable and methods (attribute and methods) (instance variable properties that are available inside the dog class)
# class Dog:

# #constructor method (use to define attribute) (self keyword is used to access instance variable) 
# self refers to the particular object using the method.
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age
#  #create object
# dog1=Dog('bingo', 24)
# print(dog1.age, dog1.name)

#define a class with instance method
# class Dog:
#     def __init__(self, name, age):
#         self.name=name
#         self.age=age

#     def bark(self):
#         print(f'{self.name}says woof!')

# dog1=Dog('Bingo', 24)
# print(dog1.bark())

#modeling a bank account
# class BankAccount:
#     #instance variable
#     def __init__(self, owner, balance=0):
#         self.owner=owner
#         self.balance=balance
# #instance method
#     def deposit(self, amount):
#         self.balance += amount
#         print(f'{amount} is deposited. this is your New Balance: {self.balance}')
#     def withdraw(self, amount):
#         if amount > self.balance:
#             print('insufficient funds')
#         else:
#             self.balance -= amount
#     def get_balance(self):
#         return self.balance

# #create object
# # create account
# account=BankAccount('goodness', 5000)
# print(account.balance)

# #call the instances methods
# account.deposit(1000)
# account.withdraw(500)
# print(account.get_balance())


#modeling things that act( a library managment system)

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author= author
    def display_info(self):
       return f'{self.title} by {self.author}'

book1 = Book('The virtuous woman', 'Goodness')
book2 = Book('The Prophet', 'Joel')
print(book1.display_info())
print(book2.display_info())

class Library:
    def __init__(self):
        self.books = []

    def add_collections(self, book):
        self.books.append(book)
    def show_books(self):
        for book in self.books:
            return book.display_info()

#create a library
library = Library()

library.add_collections(book1)
library.add_collections(book2)

print(library.show_books())

    