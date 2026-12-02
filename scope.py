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