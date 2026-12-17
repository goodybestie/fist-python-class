##single line comment   
##basic syntax of python
#case sensitive

##multiline comment
'''
basic syntax of python
- case sensitive
'''

name = 'Goody'
Name =  'Goodys'
# print(name)


#python indentation is important
# a = 10
# b = 20
# if a < b:
#     print('a is less than b')

#     #line continuation is done with a backslash (\) 
#     a=1+2+3+4+5+6+7+8+9+10\
#     +11+12+13+14+15
#     print(a)

# length = 13
# width = 5
# area = length + width
# print("Area of rectangle is:", area)

#declaring and assigning variables
# age = 25
# name = "Alice"
# height =5.9
# is_student = True

#naming conventions for variables

# first_name = "John"
# second_name = "Doe"
# print(first_name + " " + second_name)

#understanding variable types
age = 25
name = "Alice"
height =5.9
is_student = True

# print(type(age))
# print(type(name))
# print(type(height))
# print(type(is_student))

# type checking and conversion
age ="25"
# print(type(age))
# print (type(int(age)))

#dynamic typing in Python
# variable = int("10")
# print(type(variable))

# age = 25
# gender = input("Enter your Gender: ")
# print(type(gender))


'''
2. Creating Lists
3. Accessing List Elements
4. Modifying List Elements
5. List Methods
6. Slicing Lists
7. iterating over lists
8.  list comprehensions
9.  Nested Lists
'''
#creating list
lst = [1, 'hello', 1.5, True]
# print(lst)
students_name=['Goodness', 'inyene', 'samuel', 'Goodnews']
# print(students_name)

# print(students_name[-1])
# print(students_name[1:])
# print(students_name[1:3])
# print(students_name[::-1])

#modifying list elements
# students_name[0]="Goody"
# print(students_name)

#list method
# students_name.append('chris') #add an item to the end
# print(students_name)

# students_name.insert(0,'emma') #you add an item to any specific position
# print(students_name)

# num=[1,2,3,4,5,6,7,8,9,10, 10]
# num.sort()
# print(num)

# num.reverse()
# print(num)

# num.remove(5)
# print(num)

# num.index(2)
# print(num.index(10))
# print(num.count(10))
# num.pop(5)
# print(num)
# print(num)

#slicing list
'''
Summary
Slice	        Meaning      Result for nums
nums[2:6]	index 2 up to 6	[2, 3, 4, 5]
nums[:3]	first 3	[0, 1, 2]
nums[::2]	every 2nd item	[0, 2, 4, 6, 8]
nums[1::2]	every 2nd, starting at 1	[1, 3, 5, 7, 9]
nums[::-1]	reversed	[9, 8, 7, ... 0]
nums[:]	everything (a copy!)	[0, 1, ... 9]
'''

# num=[1,2,3,4,5,6,7,8,9,10]
# print(num[:])#gives all element
# print(num[::]) #gives all element
# print(num[:3]) #gives from 1st to third number
# print(num[2:]) #count from 3 down
# print(num[::2])#step afte each element
# print(num[6::])#count from seven down
# print(num[::-1])
# print(num[5:1:-1])

#iterating over lists
nums=[1,2,3,4,5,6,7,8,9,10]



# for student in students_name:
#     print(student)
# for student in enumerate(students_name):
#     print(student)

#with conditional logic [expression for item in iterable if condition]
# prices=[]

# for p in range(19):
#     if p > 10:
#         prices.append(p*2)
# print(prices)

# prices=[2,3,4,5,6,7,8,9]

# for p in prices:
#     # print(p)
#     if p < 10:
#         prices.append(p*2)
# print(prices)

#list comprehension
# lst=[]

#(basic syntax) [expression for item in iterable]

# for x in range(10):
#         lst.append(x+2)
#         # print(x)
# print(lst)

'''
A list comprehension is a short way to create a new list by 
going through each item in a collection, 
optionally changing it and/or choosing which items to keep.
'''

items_collection = [100, 200, 300]

new_list = []
#long way

for item in items_collection:
    if item==300:
        new_list.append(item)
# print(new_list)

#shortway
#(basic syntax) [expression for item in iterable]

new_collections = [[item**2] for item in range(10) ]
# print(new_collections)


new_items=[num for num in range(10) if num==5]
# print(new_items)


'''
Level 1: Warm-up (filter)
Make a list of all scores 50 and above (passed).
Make a list of all scores below 50 (failed).
'''
'''
Level 2: Transform
The teacher adds 5 bonus marks to everyone. Make a new list of the updated scores.
Make a list of all the names in UPPERCASE.
'''

# grades=["A", "C", "F"]


# scores = [50, 60, 70, 80, 90, 100]
# failure = [10, 20, 30, 40]
# names=['Goodness', 'Inyene', 'Goodnews', 'Samuel']



# passed =[score for score in scores if score >= 50]
# print(f"passed:{passed}")

# fail =[score for score in failure if score < 50]
# print(f"you failed:{fail}")

# bonus_mark=[score+5 for score in scores]
# print(bonus_mark)

# capital_names =[name.upper() for name in names]
# print(capital_names)

'''
Level 5: Challenge ⭐
Make a list of grades for every score, using this rule:
70 and above → "A"
50 to 69 → "C"
below 50 → "F"

Hint: you can put an if/else in the expression part: "A" if score >= 70 else ...
'''

# grades=["A"if score >= 70 else "C" if score >=50 else "F" for score in scores]
# print(grades)

#nested list
# lst = [[1, 2, 3,], ['a', 'b', 'c'], [True,False]]

#nested list comprehension
# lst1=['a', 'b', 'c']
# lst2=[1,2,3]

# pair=[[first, last]for first in lst1 for last in lst2]
# print(pair)

# total=[item for item in items_collection if item==300]
# print(total)







lst1=[1,2,3]
lst2=["a", "b", "c"]

pair=[[i, j]for i in lst1 for j in lst2]
# print(pair)


'''
1. introduction to tuples
2. creating tuples
3. accessing tuple elements
4. tuple operations
5. immutable nature of tuples
6. tuple methods
7. packing and unpacking tuples
8. nested tuples

'''

#introduction to tuples
'''
tuple are ordered collections of items that are immutable.
they are similar to lists, but their immutability makes them different.
'''

items=('hello','world','True',"how", 'when', 'hello')

# print(items.count('hello'))
# print(items.index('when'))


# items[0]='ready'

# num=(1,2,3,4,5)

#tuples operation
# concantinate_operation= items + num
# print(concantinate_operation)

# sum = concantinate_operation * 3
# print(sum)

# print(items[2])
# print(items[2:])
# print(items[::3])  #step

#packing and unpacking tuple 
#packed tuple (Packing puts several values into one tuple. )
pack_tuple= 1, "hello", True
# print(pack_tuple)
# Unpacking takes the values out of a tuple and puts each one into its own variable.
#unpacked tuple
# age, name, condition = pack_tuple
# print(age)
# print(name)
# print(condition)

#If you only want some values, 
# put * in front of one variable to collect "everything else" into a list:

# num = (1,2,3,4,5,6)
# *first, second, last = num
# print(first)
# print(second)
# print(last)

'''

Data Structure
1. Introduction To dictionary
1. dictionaries are unordered collections of items. they store data in key-value pairs.
Keys must be unique and immutable(e.g, strings, numbers, or tuples), while values can be any type.

2. They can contain items of different data types

2. Creating dictionay
3. Accessing dictionary Elements
4. Modifying dictionary Elements
    dictionary method
5. iterating over dictionaries
6.  Nested dictionary

'''

#creating dictionary



# students["school"]="Futurelabs"
# print(students)
# students["age"]=30
# print(students)
# students={"name":"Goodness", "age":35, "country":"Nigeria", "beautiful":True, "height":1.5}
# print(students["country"])
# del students["height"]
# print(students)

#dictionary method
# key=students.keys()
# print(key)
# value=students.values()
# print(value)
# item=students.items()
# print(item)

#iterating over dictionaries
# for key in students.keys():
#     print(key)
# for value in students.values():
#     print(value)
# for item in students.items():
#     print(item)
    
#nested dictionaries
# collection_students={
#     "students1":{"name":"Goodness", "age":35, "country":"Nigeria", "beautiful":True, "height":1.5},
#     "students2":{"name":"Goodness", "age":35, "country":"Nigeria", "beautiful":True, "height":1.5},
#     "students3":{"name":"Goodness", "age":35, "country":"Nigeria", "beautiful":True, "height":1.5},
# }

#iterating over student dictionary

# for student_key, student_info in students.items():
#     print(f" key: {student_key}, info: {student_info}")

'''
sets are a built-in data type in python used to storecollections of unique items. 
They are unordered, meaning that the elements do not follow a specific order,
and they do not allow duplicate elements. sets are useful for membership tests,
 eliminating duplicate entries 
and performing mathematical set of operations like union, intersection, 
difference, and symmetric difference.


'''
# lst_set={1, 2,3,4,5,6,6}
# print(lst_set)
# print(type(lst_set))

#do not allow duplicate element
#membership test
# print(1 and 6 in lst_set)
# print(8 in lst_set)
# print(3 in lst_set)

# lst_set={1, 2,3,4,5,6}

#modifying set element
#Basic set operation
#Adding and removing elements
# lst_set.add(7)
# print(lst_set)
#removing set
# lst_set.remove(8)
# print(lst_set)

#discard method
# lst_set.discard(10)
# print(lst_set)

#pop method
# lst_set.pop()
# print(lst_set)
#clear method
# lst_set.clear()
# print(lst_set)

#mathematical operation
lst1={1,2,3,4,5,6}
lst2={4,5,6,7,8}

#union(combine both element together)
union_set= lst1.union(lst2)
# lst2.union(lst1)
# print(union_set)

#intersection(return element that are common with each other)
intersection_set = lst1.intersection(lst2)
# print(intersection_set)

# intersectionupdate_set = lst1.intersection_update(lst2)
# print(intersectionupdate_set)

#difference
# diff_set = lst1.difference(lst2)
# print(diff_set)

# #difference_update
# diffupdate_set=lst1.difference_update(lst2)
# print(diffupdate_set)

#symmetric difference
# symmetric difference
# (common element are being removed from both element i.e unique element remain)

# symmetric_set=lst1.symmetric_difference(lst2)
# print(symmetric_set)

'''
Quick decision table
Situation	Best                        choice	Why
A shopping cart	list	order matters, duplicates allowed
One cake's details	dict	fields have names
A size: (name, inches, price)	tuple	fixed, shouldn't change
Unique categories / tags	set	no duplicates, fast checks
All cakes on the menu	list of dicts	many records with named fields
Find a cake's price by name, fast	dict {name: price}	instant lookup
'''

'''
import json loads Python's JSON tool.
json.dump(what, where) means "dump (save) this data into this file."

dump = put it in the file (like dumping things into a box)
load = take it out of the file
'''
#writing json file
# import json
# #jsonlist
# scores=[100, 200, 300]

# with open('studentscore.json', "w") as jsonfile:
#     json.dump(scores, jsonfile)

# with open('studentscore.json','r') as file:
#    content = json.load(file)
#    print(content)

#json dictionary
# import json

# from pythonfunction import local_variable
# student_details={'name':'Goody','country':'nigeria','state':'akwa-ibom'}

# with open("student_file", 'w') as file:
#     json.dump(student_details, file)
# with open("student_file", 'r') as file:
#     content=json.load(file)
#     print(content['name'], content['country'], content['state'])

#jsonnesteddictionary
# student_details=[{'name':'Goody','country':'nigeria','state':'akwa-ibom'},
#                  {'name':'Goody','country':'nigeria','state':'akwa-ibom'},
#                  {'name':'Goody','country':'nigeria','state':'akwa-ibom'}]

# with open("student_file", 'w') as file:
#     json.dump(student_details, file, indent=2 )

# with open("student_file", 'r') as file:
#     content=json.load(file)

#     for s in content:
#         print(s['name'], s['country'], s['state'])


import csv
# student=[
#     {"name": "Ada",   "score": 45},
#     {"name": "Bola",  "score": 78},
#     {"name": "Chidi", "score": 90},
# ]


'''
The idea

A CSV file is a table, and a table is just rows. Each row can be a list:
'''

#method one of  writing a csv file

# with open('table_csv.csv', 'w', newline="") as file:
#     writer = csv.writer(file)
#     writer.writerow(["name","age"])
#     writer.writerow(["goody","20"])
#     writer.writerow(["ada","19"])

#method two of writing a csv file
# student=[
#     ['name', 'age'],
#     ["goody", '20'],
#     ['ada', '19'] ]                  

# with open('table_csv.csv', 'w', newline="") as file:
#     writer = csv.writer(file)
#     writer.writerows(student)

# with open('table_csv.csv', 'r',) as file:
#    reader = csv.reader(file)
#    header = next(reader)
#    student=[[name, int(age)] for name, age in reader]
#    print(header)
#    print(student)



# student=[
#     {"name": "Ada",   "score": 45},
#     {"name": "Bola",  "score": 78},
#     {"name": "Chidi", "score": 90},
# ]

# with open('student_detail.csv', 'w', newline="") as file:
#     writer = csv.DictWriter(file, fieldnames=['name', 'score'])
#     writer.writeheader()
#     writer.writerows(student)

# with open('student_detail.csv', 'r') as file:
#     reader = csv.DictReader(file)
#     header = reader.fieldnames
#     details = [[row['name'], int(row["score"])] for row in reader]
#     print(header)
#     print(details)



'''
5. Problem three: other programs need to read your data

This is the biggest reason JSON and CSV matter in the real world.

Your data rarely stays inside one Python program. It needs to travel to:

a website written in JavaScript (your Next.js sites!)
a mobile app written in Kotlin or Swift
Excel or Google Sheets
another company's system, like Paystack
a person who just wants to open the file and read it

None of these understand Python's internal memory structure. Even another Python program can't read your RAM.

So everyone needs a shared language, a format that any program in any programming language can read and write.

JSON and CSV are shared languages for data. Python, JavaScript, Java, PHP, Excel, databases: they can all read them.

Comparison: Nigeria has hundreds of languages. When an Igbo speaker and a Yoruba speaker do business, they often use
 English or Pidgin, a common language both understand. 
JSON and CSV are the "Pidgin" of computers: not anybody's native format, but everybody understands them


CSV is used far beyond database downloads. Here are its main jobs, with real examples.

1. Exporting data (downloading)

Getting data out of a system so people can open it in Excel:

Bank statements: GTBank, Opay, Kuda etc. let you download transactions as CSV.
Paystack / Flutterwave: businesses export all their payments as CSV for accounting.
School portals: download a class's results.
Shop dashboards: "download this month's orders" 

2. Importing data (uploading in bulk)

The opposite direction: putting many records into a system at once instead of typing them one by one:

Schools: upload 500 new students from an Excel sheet instead of entering each by hand.
Online shops (Shopify, Jumia sellers): upload hundreds of products with prices at once.
Email marketing (Mailchimp): upload a contact list of customers.
Phone contacts: Google Contacts imports and exports CSV.
Payroll: upload staff names, account numbers and salaries to pay everyone at once.
3. Moving data between different systems (migration)

Two programs that can't talk to each other can both read CSV:

A business switches from one accounting app to another: export CSV from the old one, import into the new one.
Moving data from Excel into a database, or from one database to another.

CSV works as a neutral middle format that almost every system accepts.

4. Data analysis and data science

This is one of the biggest uses. Almost every dataset starts as a CSV:

Government and public data: population figures, election results, COVID statistics.
Kaggle (a data science website): thousands of free CSV datasets to practise with.
Python's pandas library (you'll meet it later) loads a CSV in one line:
import pandas as pd
data = pd.read_csv("sales.csv")
Analysts use CSVs to answer questions like "which product sold most in December?"
5. Machine learning / AI

Training data for AI models is very often stored in CSV files: for example house sizes and prices, 
used to train a model that predicts prices.

6. Reports and record keeping
Attendance lists, exam results, inventory/stock records, sales reports.
Many small businesses keep their records in spreadsheets, which are easily saved as CSV.
'''

    

 
   # skip the header
# each row is a list of STRINGS
#CSV is just text and doesn't remember types. Everything comes back as a string:

# reader = csv.reader(file)     # bookmark at row 1

# header = next(reader)         # take row 1 → ['name', 'country', 'score']
                              # bookmark now at row 2

# for row in reader:            # loop starts from where the bookmark is: row 2
    # print(row)
   
'''
Functions in Python
1.  Introduction to Functions
2.  Defining Functions
3.  Calling Functions
4.  Function Parameters
5.  Default Parameters
6.  Variable Length Arguments
7.  Return Statement

Definition:
A function is a block of code that performs a specific task.
 Functions help in organizing code, reusing code and improving readability.
'''
#function basic syntax
#syntax
def function_name(parameters):
    '''Docstring'''
    #Function body
    return expression

#defining function
# def greetings(name):
#     '''this functions welcome student into python class'''
#     print(f'{name} welcome to python class')

#calling function
# greetings("goodness")

# def even_number(num):
#     if num%2==0:
#         print(f'{num} is an even num')
#     else:
#         print('this is odd numm')
# even_number(24)

#function parameter
# def add(a, b):
#     sum= a + b
#     print(sum)
# add(2, 4)

# def multiply():
#     total = 100 * 2
#     return total


# def divistion(c, d):
#     return c//d
# result=divistion(10, 5)
# print(result)

# #Default Parameters

# def greetings(name="goodness"):
#     print(name)
# greetings()

#variable length argument

#positional argument
#  * refrerces postional argument

# def positional_arg(*position):
#     print(position)
# positional_arg(1,2,3,4,5,6,'krish', True)

#The * packs all the positional arguments into one tuple. It's tuple packing.

#keywords argument makes use double **
# def student_details(**details):
#     print(details)
# student_details(name='goodness', state='akwaibom', score=78)

#combination of both argument
# def combination_argument(*position, **details):
#     print(f'this is positional argument {position} this is keyword argument {details} ')
# combination_argument(1,2,3,4,5,6,'krish', True, name='goodness', state='akwaibom', score=78 )

#return statement
#The return statement ends a function and sends a value back to the place where the function was called.
# def add(a, b):
#    return a + b #function ends here
# # result= add(2, 4)
# # print(result)
# print(add(2, 4))

'''
Lambda functions in python
lambda functions are small anonymous functions defined using the lambda keyword.
they can have any number of arguments but only one expressions. 
They are commonly used for short operations or as argument to higher-order functions.


Anonymous functions are functions that are defined without a name.
is basically a function without a name. It is also called a lambda function.
'''

#syntax
# lambda arguments: expression

# lambda_example = lambda a, b: a + b
# print(lambda_example(2, 4))

# #multiple expression using tuple
# lambda_example = lambda a, b:(a + b, a*b, a-b)
# print(type(lambda_example(2, 4)))


#regular function that print out my name
# def my_name(name):
#     print('my name is', name)
# my_name('goodness')

#write a lambda function that print out your name
# name= lambda name: name
# my_name='goodness'
# print(name(my_name))

#multiple argument with lambda function
# multiple_argument= lambda a, b, c, d: a+b+c-d 
# print(multiple_argument(2, 4, 6, 8))  


#using lambda function to square each number in the list
'''
The map() function applies a given function to all items in
an input list (or any other iterable) and returns a map object (an iterator).
this is particularly useful for transforming data
in a list comprehensively.
'''
#map(function, iterable)

#method one

# number_list = [2]  #input list

# squared_numbers = lambda x: x**2  #function
# sum = list(map(squared_numbers, number_list))
# print(sum)

# #method 2
# num=['1', '2', '3', '4']
# print(list(map(lambda x: x**2, number_list)))

# #using map to convert string to int
# num=['1', '2', '3', '4']
# print(list(map(int, num)))

# # print(list(map(lambda x: x**2, num)))

# #map convert words to uppercase
# words=['goody']
# print(list(map(lambda word: word.upper(), words)))
# print(list(map(str.upper, words)))

# #lambda function with dictionary
# student = [{'name': 'Goodness', 'age': 20, 'score': 78},
#            {'name': 'Inyene', 'age': 25, 'score': 88},
#            {'name': 'Goodnews', 'age': 30, 'score': 98}]



# print(list(map(lambda x: x['age']>20, student)))  #map act with true or false


'''
filter function
The filter() function constructs an iterator from elements of an iterable for which a function returns True.
It is used to filter out items from a list(or any other iterable) based on a condition.
The filter() function takes two arguments: a function and an iterable.
'''
#lambda function with dictionary
# student = [{'name': 'Goodness', 'age': 20, 'score': 78},
#            {'name': 'Inyene', 'age': 25, 'score': 88},
#            {'name': 'Goodnews', 'age': 30, 'score': 98}]




# print(list(filter(lambda x: x['age']>20, student))) 

# number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10] 

# print(list(filter(lambda even_number:even_number%2==0, number_list)))  #filter act with true or false)))


# print(type(num))

# set()
# list()

#scope is a variable that exits in the area of your code where it was created. It can be local or global.
#local variable
# def local_variable():
#     total = 100 + 200 #local variable is declared inside a function and can only be accessed inside the function
#     print(total)
# local_variable()



#global variable a variable that is declared outside a function and can be accessed anywhere in the code.
# num = 13
# def global_variable():
#     print(num) #global variable can be accessed inside a function   
# global_variable()



# num = 16
# def print_global_variable(num):
#     return num
# print_global_variable(6)
# print(num)

#decompostion
'''
Big job: "Print a student's report: average of their scores and their grade."

That's too much to think about at once, so split it:

Job 1: work out the average
Job 2: turn the average into a grade
Job 3: put it together and print the report
'''

# def student_average(score):
#     return sum(score) // len(score)
    

# def student_grade(grade):
#     if grade >= 70:
#        return 'A'
#     elif grade >= 50:
#         return "C"
#     else:
#         return "F"
    
# def student_report(name, scores):
#     average = student_average(scores)
#     grade = student_grade(average)
#     print(name, average, grade)
# student_report('ada', [45, 50, 60, 70, 100, 100])


# '''
# Problem: A teacher records attendance for a student as a list of 1s (present) and 0s (absent). 
# The program counts the days present, calculates the attendance percentage, 
# and gives the message "Good attendance" if it's 75% or more, otherwise "Poor attendance".

# 1. records attendance()
# 2. attendance_percentage()
# 3. attendance_message()
# 4. attendance_report()

# '''
# count = [0,1,1,0,1,0,1,0]

# def records_attendance(records):
#     return records.count(1)  #4

# def attendance_percentage(present, total):
#     return present / total 

# def attendance_message(rate):
#     if rate >= 75:
#         return 'Good attendance'
#     return 'Poor attendance'

# def attendance_report(records):
#     present= records_attendance(records)
#     rate = attendance_percentage(present, len(records))
#     return attendance_message(rate)
# print(attendance_report(count))

# '''
# A student buys some pens. 
# Calculate the cost (price × number of pens), add ₦100 for a nylon bag, then print "You pay ₦___".
# '''
# def calculate_pen():
#    return 100 * 5

# def add_pen():
#    return calculate_pen() + 100 

# def total():
#     sum = add_pen()
#     print(f'you pay N{sum}') 
# total()



# def function_name(name):
#     print( name)
# function_name('goody')


# def calculate_pen( quantity):
#     price = int(input('Enter quantity of pen'))
#     return price * quantity


# def add_bag(cost):
#     return cost + 100


# def show_bill(quantity):
#     cost = calculate_pen( quantity)
#     total = add_bag(cost)
#     print(f"You pay N{total}")
# show_bill(100)







'''
Comparison: think of a school.

A classroom whiteboard: notes written there are only for that classroom. Students in another 
class can't see them, and the board is wiped when class ends.
The school noticeboard at the entrance: everyone in the school can read it.

In Python:

the whiteboard = local scope (inside a function)
the noticeboard = global scope (the main part of your file)
'''


'''
One story: a restaurant 🍲

A restaurant has to serve jollof rice with chicken. That's a big job, so:

The manager splits the job among staff: one person cooks rice, one fries chicken, one plates the food. → Decomposition
The customer just orders "jollof and chicken" and gets a plate. 
They never see the kitchen or know the recipe. → Abstraction
Each cook has their own station with their own pot and notes.
 The rice cook's pot is not the chicken cook's pot. What happens at one station stays there. → Scope
'''
'''
One-line definitions to remember (and teach)
Decomposition: break a big problem into small functions.
Abstraction: use a function by its name, without knowing its insides.
Scope: a variable only exists in the part of the code where it was created.
'''






#scope
#local scope: variable declared inside a function is local to that function
#  and cannot be accessed outside the function

# def local_scope():
#     local_variable = "I am a local variable"
#     print(local_variable)

# local_scope()

#another example of local scope

# def local_scope_example(name):
#     local_variable = f"I am a local variable, {name}"
#     print(local_variable)
# local_scope_example("Goodness")s                                                                                    


#iterating over list


# scores = [50, 60, 70, 80, 90, 100]
# #long method
# # names = ['ada', 'tunde', 'chioma']. Which line makes ['ADA', 'TUNDE', 'CHIOMA']?


# # for score in scores:
# #     if score >= 50:
# #         print(score)
# #short method
# #with conditional logic [expression for item in iterable if condition]
# total_score =[score for score in scores if score >= 50]
# print(total_score)


# def multiple_argument(name, age):
#     print(age, name)
# multiple_argument(30, 'goodness')

# def add(a, b):
#     a + b

# print(add(2, 3))

# words = ["banana", "kiwi", "apple"]
# print(sorted(words, key=lambda w: len(w)))

#sorted method sorts the list in ascending order by default.
#sorted method takes a key parameter that allows you to specify a function to be called on each
#  list element prior to making comparisons.

#how many parameters does sorted method take?
#  sorted method takes two parameters,
#  the iterable to be sorted and an optional key function that specifies a 
# function to be called on each list element prior to making comparisons.
#so key is a parameter of sorted method that takes a function as its value.

# x = 0

# if x:
#     print("yes")
# else:
#     print("no")




'''
Understanding Exceptions
Exception handling in Python allows you to handle errors gracefully and take corrective actions without
stopping the excution of the program. This lesson will cover the basics of exceptions, including how to use except, else and finnaly blocks

What are Exceptions?
exceptions are events that disrupt the normal flow of a program. They occur whn an error is encountered during program execution. 
Common exceptions include.
'''
'''
"Failure" in Python usually means an exception, an error that stops the program.
ValueError    KeyError    NameError    FileNotFoundError    ZeroDivisionError
'''
#syntax pattern:
# try:
#     # code that might fail
# except SomeError:
#     # code to handle the error

# try:
#     num = int('hello')
#     print(num)
# except ValueError:
#     print("That's not a number!")

# try:
#     num = hello
#     print(num)
# except NameError:
#     print("wrong naming")

#handle multiple exceptions error

# try:
#     input = int(input("Enter a number: "))
#     num = 10 / input
#     print(num)
# except ValueError:
#     print("That's not a number!")
# except ZeroDivisionError:
#     print("You can't divide by zero!")


#code that executes only if no exception occurs or were raised.
# try:
#     input = int(input("Enter a number: "))
# except ValueError:
#     print("That's not a number!")
#     # the else clause is excuted after the try clause completes successfully and no exception is raised.
# else:
#     print("You entered a valid number:", input)
# finally: print("This block always executes, regardless of exceptions.")


'''
pathlib: working with file paths
'''
from pathlib import Path

# p = Path("note.tsx")
# print(p.exists())
# p.write_text('hello')
# print(p.exists())
# print(p.read_text())
# print(p.name)
# print(p.stem)
# print(p.suffix) 

# new_folder = Path('python-class')
# new_folder.mkdir(parents=True, exist_ok=True)  #make directory creates new folder
# file = new_folder / 'student.txt' #create a newfile for an existing folder
# file.write_text('hello')

# print(p.exists())
#pathlib API
# try:
#     p = Path("note.tsx")
#     p.read_text()
#     print('successful')
# except  FileNotFoundError:
#         print('fail to execute')

#datetime API

import datetime

#date
# my_date = datetime.date(2026, 12, 11)
# print(my_date)
# today = datetime.date.today()
# print(today)

# time = datetime.datetime("03, 34, 01")
# print(time)

# today_time=datetime.datetime.now()
# print(today_time)

# now = today_time.strftime('%H:%M:%S')
# print(now)

#datetime api

# try:
#     datetime.datetime.strptime("25-12-2026", "%d/%m/%Y")  #year must be capital letter
#     print('correct todays date')
# except ValueError:
#     print('value error')

# import json

# try:
#     json.load('hello')
#     print('correct')
# except:
#     print('wrong syntax')


'''
os doesn't read or write files itself. It only builds the path and makes folders. 
To read and write, you use Python's built-in open() with the path os built for you.
'''
#os environment
import os

# os.makedirs('notes', exist_ok=True)  #meaning it okay if it already exists

#creating a file path
# path = os.path.join('school', 'student.tsx')
# print(path)

#os envronment
'''
Why do we need this?

To keep secrets out of the code.

Imagine your program uses a password or a Paystack key. 
If you write it inside the code and share the code on GitHub, everyone can see it. 

Instead, the password goes in an environment variable on your computer, and the code just reads it:
'''

'''
System-ish APIs: talking to the machine and to other programs on it
'''
# print(os.environ.get('USERNAME'))
# print(os.environ.get('COMPUTERNAME'))
# print(os.environ.get('MY_PASSWORD'))
# print(os.environ.get('SCHOOL_NAME'))
# print(os.environ.get('RAM'))

# import time

# # time.sleep(3)  
# # print('go to bed')

# #subprocess or a thin process
# import subprocess
# import sys


'''
Line by line:

Code	                                Meaning
subprocess.run([...])               	run another program
[sys.executable, "--version"]	        the program (Python itself) + what to tell it (--version)
capture_output=True	                    catch the program's answer instead of just showing it
text=True                              	give the answer as normal text
result.stdout                       	the program's answer
result.returncode                   	0 = success; any other number = it failed
'''

# this is the same as typing python version in your terminal
# result = subprocess.run([sys.executable, '--version'], capture_output=True, text=True)

# print(result.stdout)
# print(result.returncode)


# start = time.perf_counter() #start the stopwatch
# print(start)


'''

1. What Network APIs are.
2. What HTTP is and how it works.
3. Making HTTP requests using Python.
4. Understanding HTTP status codes.
5. Converting JSON responses into Python dictionaries.
6. Handling missing keys in API responses.
7. Understanding HTML error pages versus JSON responses.
'''
'''
What is HTTPs and how it works
HTTP stands for Hypertext Transfer Protocol.

HTTP is a communication protocol that defines how information is requested and transferred between
clients and servers over a network.

A protocol is simply a set of rules that devices and applications follow when communicating.

When you visit a website, your browser communicates with a web server using HTTP or its secure version, HTTPS.

When your Python application communicates with an API, it can also use HTTP or HTTPS.

'''
#made an http request against a public api(no key)
# import requests

# response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
# print(response)

#converting json into a python object
#json convert data into into a python object

# try:
#     response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
#     data = response.json()
#     print('phone-number:', data['phone'])
# except KeyError:
#     print('data key not found')




# print(data)
# for i in data:
#     print(i)

# print("Title:", data['title'])
# print("Body:", data['body'])

#html error page vs json

# response = requests.get('https://example.com')

# print(response.headers.get('Content-Type'))

# response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
# print(response.headers.get('Content-Type'))

# response = requests.get('https://jsonplaceholder.typicode.com/users')
# data = response.json()
# # print(data)


# new_data_collection = []

# for item in data:
#     new_data_collection.append({
#         "name": item['name'],
#         "username": item['username'],
#         "email": item['email'],
#         "address": item['address']['street'],
#     })

# # print(new_data_collection)

# import json

# try:
#     with open('user.json', 'w',) as file:
#         json.dump(new_data_collection, file, indent=4)
# except:
#     print('error-found')

# with open('user.json', 'r',) as file:
#     content = json.load(file)
#     # print(content)
#     for data in content:
#         print({
#              "name": data['name'],
#              "username": data['username'],
#              "email": data['email'],
#              "address": data['address'],
#         })


'''
Classes and Objects

Object-Oriented Programming(OOP) is a programming paradigm that uses 'objects' to design applications
and computer programs. OOP allows for modeling real-world scenarios classes and objects. 
This lesson covers the basics of creating
classes and objects, including instance variables and methods.
'''

#A class is a blue print for creating objects. Attributes, methods

class Car:
    pass

spider=Car()
spider.windows=4
print(spider.windows)
lexus=Car()
lexus.door=4
# print(lexus.windows)
# print(dir(lexus))

##init is a constructor we can use to perform some certain attribute

#instances variables
 #constructor method (use to define attribute) (self keyword is used to access instance variable) 
# self refers to the particular object using the method.
# class Dog:
#     #instances variables
#     def __init__(self, name, age):
#         self.name= name
#         self.age= age

#     #instaces method
#     def bark(self):
#         return f"{self.name} is barking"
        
# my_dog= Dog('Bingo', 10)
# print(my_dog.bark())

#a simple bank transaction
# class BankAccount:
#     def __init__(self, name, balance=0):
#         self.name=name
#         self.balance=balance

#     def deposit(self, amount):
#       self.balance += amount
#       return f'{self.name} {amount} is deposited. New balance: {self.balance}'

#     def withdrawal(self, amount):
#         if amount>self.balance:
#            return 'insufficient funds'
#         else:
#              self.balance -= amount 
#              return f'{amount} withdrawn. New balance: {self.balance}'
        
        

# user1=BankAccount('goody', 5000)
# user2 = BankAccount("inyene", 3000)

# print(user1.deposit(1000), user1.withdrawal(200))
# print(user2.deposit(3000), user1.withdrawal(400))

# class Books:
#     def __init__(self, title, author):
#         self.title=title
#         self.author=author

#     def display_info(self):
#         return f'{self.title} by {self.author}'

# author1 = Books('The Prophet', 'Joel')
# author2 = Books('The Virtuous Woman', 'Goodness')

# print(author1.display_info())
# print(author2.display_info())


#create a library that stores the  book

# class Library:
#     def __init__(self):
#         self.books = []

#     def book_shelfs(self, book):
#         self.books.append(book)

#     def show_books(self):
#         for book in self.books:
#             print(book.display_info())

# my_library = Library()

# my_library.book_shelfs(author1)
# my_library.book_shelfs(author2)

# my_library.show_books()


#create a classroom

# class Student:

#     def __init__(self, name, score): 
#         self.name = name
#         self.score = score

# Student1 = Student('Goodness', 85)
# Student2 = Student('Good', 40)
# Student3 = Student('Goody', 30)
 


# class ClassRoom:
#     def __init__(self):
#         self.students = []

#     def add_student(self, student):
#         self.students.append(student)

#     def show_students(self):
#         for student in self.students:
#             print(f"{student.name}: {student.score}")

# all_student = ClassRoom()

# all_student.add_student(Student1)
# all_student.add_student(Student2)
# all_student.add_student(Student3)

# all_student.show_students()
           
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
#         self.name=name
#         self.salary=salary

#     def show_details(self):
#         print(f'{self.name} is earning {self.salary} in a month')

# class Manager(Employee):
#     def manager(self):
#         print(f'{self.name} is a manager in futurelabs')

# class Developer(Employee):
#     def developer(self):
#         print(f'{self.name} is a developer')

# manager=Manager('Edidiong', 2000)
# developer=Developer('Goodness', 4000)

# manager.manager()
# manager.show_details()

# developer.developer()
# developer.show_details()

'''
Understanding super()
Sometimes a child class needs to add its own attributes while still using the parent's constructor.

That is where super() comes in.
'''

# class Employee:
#     def __init__(self, name, salary):
#         self.name=name
#         self.salary=salary

#     def show_details(self):
#         print(f'{self.name} is earning {self.salary} in a month')

# class Developer(Employee):
#     def __init__(self, name, salary, programming_language):
#         super().__init__(name, salary)
#         self.programming= programming_language

#     def developer(self):
#         print(f'{self.name} is a developer she writes code using {self.programming}')

# developer=Developer('Goodness', 2000, 'Python programming language')
# developer.developer()
# developer.show_details()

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

# class engine:
#     def start(self):
#         print('engine is started')

# class Car:
#     def __init__(self):
#         self.car= engine()

#     def car_engine(self):
#         self.car.start()
#         print('car is moving')

# moving_engine=Car()
# moving_engine.car_engine()

'''
Question 1: Animal System (10 marks)

Create a parent class called Animal.

Requirements:
1. Give it two attributes: name and color.
2. Create a method called eat() that prints "The animal is eating.".
3. Create two child classes called Dog and Cat.
4. The Dog class should have a method called bark().
5. The Cat class should have a method called meow().
6. Create objects of both child classes.
7. Demonstrate that both child classes can access the parent's eat() method.
'''

'''
COMPOSITION 

Question 4: Computer System (10 marks)

Create three classes:
- Processor
- RAM
- Computer

Requirements:
1. The Processor class should have a brand attribute and a process() method.
2. The RAM class should have a capacity attribute and a display_info() method.
3. The Computer class should contain a Processor object and a RAM object.
4. Create a method called show_specifications() inside the Computer class.
5. The method should display the processor brand and RAM capacity.
6. Create a computer object and test it.
'''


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
            raise ValueError('amount must be greater than 0')
        
        self.name= name
        self.balance = balance

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError('amount must be greater than 0')
        self.balance += amount
        print(f"successfully deposited: {amount} New balance:{self.balance}")

    def withdrawal(self, amount):
         if amount <=0 :
             raise ValueError('amount must be greater than 0')
         elif amount > self.balance:
             raise ValueError('insufficient funds')
         else:
             self.balance -= amount
             print(f'witdrawal successful. New balance {self.balance}')


bank_transaction=BankAccount('Goody', 0)

bank_transaction.deposit(1000)
bank_transaction.withdrawal(200)