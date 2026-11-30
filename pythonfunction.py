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

#syntax
def function_name(parameters):
    '''Docstring'''
    #Function body
    return expression

#defining function
# def even_or_odd(num):
#     if num%2==0:
#         print('this is even num')
#     else:
#         print('this is odd number')

#calling function
# even_or_odd(24)

#function with multiple parameter
# def add(a,b):
#     return a+b
# result=add(2,4)
# print(result)

#default function
# def greet(name='goody'):
#     print(f'hello {name} welcome to python function')

# greet('goodness')

#variable length argument
#positional and keywords arguments

#positional argument
# def print_numbers(*args): # * refrerces postional argument
#     for num in args:
#         print(num)
# print(1,2,3,4,5,6,7,5,'krish')

#keyword argument uses double**
#all the paramenter will be in the form of key value pairs
# def print_details(**kwargs):
#     for key, value in kwargs.items():
#         print(f'{key}: {value}')

# print_details(name='goodness', state='akwaibom', country="nigeria") 

# def argument_combination(*args, **kwargs):
#     for num in args:
#         print(f'postional argument: {num}')
#     for key, value in kwargs.items():
#             print(f'{key}: {value}')

# argument_combination(1,2,3,4,5,6,7,5,'krish', name='goodness', state='akwaibom', country="nigeria")

#python return statement
def multipy(a,b):
    return a*b

print(multipy(2, 4))


#scope
'''
Scope is the area of your code where a variable exists and can be used.

two types of scope;local and global scope

Comparison: think of a school.

A classroom whiteboard: notes written there are only for that classroom. Students in another class can't see them, and the board is wiped when class ends.
The school noticeboard at the entrance: everyone in the school can read it.

In Python:

the whiteboard = local scope (inside a function)
the noticeboard = global scope (the main part of your file)
'''

#Local variables: live only inside the function
def local_variable():
    total = 100 + 200
    print(total)
local_variable()

#Parameters are local too:
def local_parameters(name):
    print(name)
local_parameters('goody')

#So how do you get a value out of a function? you use the return keyword

def local_parameters():
  total = 100 * 2
  return total # hand the value OUT of the function
result = local_parameters()
print(result)

#Global variables: visible everywhere
'''
A variable created outside any function, in the main part of the file, is global.
Functions can read it:
'''
#global variables
greetings='welcome to module 4 of python class'

def global_variable(name):
    print(f'hell {name}, {greetings}')
global_variable('goodness')

#creating both local nd global variable inside one function

score = 10
def scope_combination():
    score = 20
    print(f'your score: {score}')
scope_combination()
print(score)