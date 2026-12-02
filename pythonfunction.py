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


