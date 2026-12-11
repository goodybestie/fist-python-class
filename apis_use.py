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

The standard library ("stdlib") is the set of modules that come with Python: json, csv, pathlib, datetime no installing needed.


Python's Standard Library is a vast collection of modules and packages that come
bundled with python, providing a wide range of functionalities out of the box.
here's an overview of some of the most commonly
used modules and packages in the python standard library.


how to read documentation: help() and visit https://docs.python.org/3/library/
'''

import json

# help(json.dump) # this shows the 4 things: call, arguments, result, failure

'''
pathlib: working with file paths

file handling is a crucial part of any programming language. Python provides built-in functions and methods to read
from and write to files, both text and binary. this lesson will cover the basics of file handling,
 including reading and writing text files and binary files.

A modern, friendlier way to work with files than plain open(): plain open() is a function,
 pathlib is a module with classes and methods.
pathlib.Path objects represent files and directories, 
and have methods to read/write them, check if they exist, and more.

A file is not just a text inside your code it is the address of a file on the machine

Lesson: Why do we need pathlib?

In Module 3, we worked with files using open(). 
That works. But when you work with files, you need to do more than read and write:

Does the file exist?
What's the file's name or extension (.txt, .csv)?
Make a folder
List all files in a folder
Build a path like data/students.csv

The old way needs different tools for each job: open() It's messy.

pathlib puts everything about a file in ONE object. You make a Path once, then ask it to do things.

Comparison:
the old way is like having a separate remote for the TV, decoder, fan and AC. pathlib is one universal remote.
pathlib puts everything about a file in ONE object. You make a Path once, then ask it to do things.
'''

from pathlib import Path

# p = Path('note.txt') #txt is 

# print(p.exists())
# p.write_text('helo')
# print(p.exists())
# print(p.read_text())
# print(p.name)
# print(p.stem)
# print(p.suffix)

#the 4 contract
# try:
#     p = Path('note.txt')
#     print(p.read_text())
# except FileNotFoundError:
#     print('file doesnot exist')

'''
🏁 Classwork (small)
Make a Path for "diary.txt". Print whether it exists.
Write "Today I learned pathlib" into it.
Read it back and print it.
Print its name, stem and suffix.
Make a folder called "backup", then write the same text into backup/diary.txt using /.
⭐ List all .txt files in your folder.
'''
new_directory = 'package'

# newfile = Path('diary.txt')
# print(newfile.exists())
# newfile.write_text( "Today I learned pathlib")
# print(newfile.read_text())
# print(newfile.name, newfile.stem, newfile.suffix)

# Path("backup").mkdir(exist_ok=True) #this
# (Path("backup") / "diary.txt").write_text("Today I learned pathlib")

# for f in Path(".").glob("*.txt"):
#     print(f.name)





import os
# print(os.mkdir("data"))
# print(os.makedirs("data", exist_ok=True)) 
print(Path('school/class').mkdir(parents=True, exist_ok=True))    # no error, even if it exists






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

import datetime

# today = datetime.date.today()
# print(today)

# date = datetime.date(2026, 11, 18)
# print(date)

# now = datetime.datetime.now()
# now= now.strftime('%H:%M:%S')
# print(now)

# d = now.strptime("25/12/2026", "%d/%m/%Y")
# print(d)                               # 2026-12-25 00:00:00

# try:
#     datetime.datetime.strptime("25-12-2026", "%d/%m/%Y")
#     print('correct date format')
# except ValueError:
#     print('wrong date format')


# import json

# try:
#     json.loads("hello")
# except json.JSONDecodeError as error:
#     print("Not valid JSON:", error)
# Not valid JSON: Expecting value: line 1 column 1 (char 0)

'''
"System-ish APIs: talking to the machine and to other programs on it"
In simple words: your Python program asking the computer for things.

Python can ask the computer:

What Python asks	                    Topic in the bullet	            Python tool
"Save or read this file"	            files	                        pathlib / open()
"What settings do you have?"	        environment	                    os.environ
"What time is it? Wait 2 seconds."	    time	                        time
"Run another program for me"	        process                     	subprocess

That's it: 4 small things. You already know files from the pathlib lesson, so only 3 are new.

Comparison: your Python program is like a worker in an office. Sometimes it needs to:

open the filing cabinet (files)
check the notice board (environment)
look at the wall clock (time)
ask another worker to do a job (another program)

2. Environment: the computer's notice board
What is it?

Your computer keeps settings that any program can read. 
They're called environment variables. Each one has a name and a value, just like a dictionary.

Windows already has some, for example:

USERNAME → your Windows username
COMPUTERNAME → your computer's name
'''

#how to read evironment variable
import os

print(os.environ.get("USERNAME"))       # e.g. USER
print(os.environ.get("COMPUTERNAME"))   # e.g. DESKTOP-AB12CD

'''
Why do we need this?

To keep secrets out of the code.

Imagine your program uses a password or a Paystack key.
 If you write it inside the code and share the code on GitHub, everyone can see it. 
 Instead, the password goes in an environment variable on your computer, and the code just reads it:

Instead, the password goes in an environment variable on your computer.
os.environ works like a dictionary, so you use .get() the same way.

'''
#reads it:
# import os

# password = os.environ.get("MY_PASSWORD")

# #What if it doesn't exist? (the failure)
# print(os.environ.get("SCHOOL_NAME"))                  # None (no crash)
# print(os.environ.get("SCHOOL_NAME", "Python Class"))  # Python Class (a default)
# print(os.environ["SCHOOL_NAME"])                      # ❌ KeyError (crash)