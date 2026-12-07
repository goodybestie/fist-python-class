'''
API = Application Programming Interface: 
a defined way for your code to use something it doesn't own,
without knowing how it works inside.


You've used APIs all along

You called	            That's an API because...

len(scores)	            you don't know how Python counts, you just call it
json.dump(data, file)	you don't know how JSON text is built
csv.writer(file)	    you don't know how commas and quotes are handled

This is abstraction


The 4 things every API call has

The module says "call / arguments / result / failre." For every API you ever use,
 ask these 4 questions:

#	Question	                          int("42")	         Restaurant

1	Call: what do I call?	              int	             the waiter
2	Arguments: what do I give it?	      the text "42"	     your order
3	Result: what comes back?	          the number 42      the food
4	Failure: what happens when it goes wrong?	int("hello") → ValueError	"we've run out"



What you do NOT need to know:
how it works inside. You need the contract (those 4 things), not the kitchen.
"Code generators will write the call for you; your job is to explain what went in, 
what came back, and what failure means."

"Failure" in Python usually means an exception, an error that stops the program.
ValueError    KeyError    NameError    FileNotFoundError    ZeroDivisionError
'''

# number= int('42')
# print(number)

#syntax pattern:
# try:
#     # code that might fail
# except SomeError:
#     # code to handle the error

# try:
#     number = int('hello')
#     print(number)
# except ValueError:
#     print('Thats not a number')
# print('this is how to catch an error')


# try:
#     int("hello")
# except ValueError as error:
#     print("Problem:", error)

# try:
#     scores = [45, 78]
#     print(scores[5])
# except IndexError:
#     print("That position doesn't exist")
# except ValueError:
#     print("Bad value")

'''
Rule: only catch errors you expect and know how to handle. 
Never write a bare except: that catches everything, because it hides real bugs.


Part 2: Language and standard-library APIs

The standard library ("stdlib") is the set of modules that come with Python: json, csv, pathlib, datetime, os... no installing needed.

how to read documentation: help() and visit https://docs.python.org/3/library/
'''

import json

help(json.dump) # this shows the 4 things: call, arguments, result, failure

'''
pathlib: working with file paths

A modern, friendlier way to work with files than plain open():
'''

# from pathlib import Path

# p = Path("notes.txt")

# print(p.exists())        # False (not created yet)
# p.write_text("hello")    # create the file and write to it
# print(p.exists())        # True
# print(p.read_text())     # hello
# print(p.name)            # notes.txt
# print(p.stem)            # notes
# print(p.suffix)          # .txt

# try:
#     Path("missing.txt").read_text()
# except FileNotFoundError as error:
#     print("Couldn't find it:", error)
# Couldn't find it: [Errno 2] No such file or directory: 'missing.txt'

'''
datetime: dates and times
'''

# from datetime import datetime, date

# now = datetime.now()
# print(now)          # e.g. 2026-12-03 10:15:42.123456
# print(type(now))    # <class 'datetime.datetime'>, a datetime object, not a string!

# import json

# try:
#     json.loads("hello")
# except json.JSONDecodeError as error:
#     print("Not valid JSON:", error)
# Not valid JSON: Expecting value: line 1 column 1 (char 0)

'''
2d. json as an API
You know json.load and json.dump. Now the failure side:

Call	json.loads(text)
Arguments	a string of JSON text
Result	a Python dict/list
Failure	json.JSONDecodeError if the text isn’t valid JSON

'''
# import json

# try:
#     json.loads("hello")
# except json.JSONDecodeError as error:
#     print("Not valid JSON:", error)
# Not valid JSON: Expecting value: line 1 column 1 (char 0)