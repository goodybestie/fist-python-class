'''
What is JSON?

JSON is a text format that looks almost exactly like Python lists and dicts. 
Python has a built-in tool called json that can:

turn your list or dict into JSON text and save it, and
read JSON text and turn it back into a real list or dict.

import json loads Python's JSON tool.
json.dump(what, where) means "dump (save) this data into this file."

dump = put it in the file (like dumping things into a box)
load = take it out of the file

What is CSV?

CSV means Comma-Separated Values.
It's a table stored as text. Each line is a row, and commas separate the columns:

Module 3.3 is about how to write your data into the notebook (a file on disk) 
and read it back later.
The idea

A CSV file is a table, and a table is just rows. Each row can be a list:
'''

import json

scores=[1,2,3,4,5]
with open("new.json",'w') as file:
    json.dump(scores, file)

#loaditback(read)
with open('new.json','r') as file:
    scores=json.load(file)
print(scores)



student = {"name": "Ada", "score": 78, "passed": True}

with open("student.json", "w") as file:
    json.dump(student, file, indent=2)

#The real-world shape: a list of dicts

students = [
    {"name": "Ada",  "score": 45},
    {"name": "Bola", "score": 78},
    {"name": "Chidi","score": 90},
]

with open("students.json", "w") as file:
    json.dump(students, file, indent=2)

import json

with open("students.json", "r") as file:
    students = json.load(file)

for s in students:
    print(s["name"], "scored", s["score"])

#csv
import csv

students = [
    {"name": "Ada",   "score": 45},
    {"name": "Bola",  "score": 78},
    {"name": "Chidi", "score": 90},
]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(students)

#read csv
with open("students.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        print(row)
#CSV is just text and doesn't remember types. Everything comes back as a string:


import csv
students = [
    ["name",  "country", "score"],   # header row
    ["Goody", "nigeria", 78],
    ["Ada",   "ghana",   90],
]  #writting all rows at once


# with open('student_files.csv', 'w', newline='') as file:  # newline stops blank lines appearing between rows on Windows
#      writer = csv.writer(file)
#      writer.writerow(["name",  "country", "score"])
#      writer.writerow(["Goody", "nigeria", 78])
#      writer.writerow(["Ada",   "ghana",   90])

with open('student_files.csv', 'w', newline='') as file:  # newline stops blank lines appearing between rows on Windows
     writer = csv.writer(file)
     writer.writerows(students)


#inserting into list and converting score to int
# with open('student_files.csv', 'r') as file:  
#     reader = csv.reader(file)
#     header = next(reader)
#     students = [[name, country, int(score)] for name, country, score in reader]
#     print(header)
#     print(students)


students = [
    {"name": "Ada",   "score": 45},
    {"name": "Bola",  "score": 78},
    {"name": "Chidi", "score": 90},
]

with open('students_csv.csv', 'w', newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["name", "score"])
    writer.writeheader()
    writer.writerows(students)

with open('students_csv.csv', 'r') as file:
    reader = csv.DictReader(file)
    header = reader.fieldnames
    student = [[row["name"], int(row['score'])] for row in reader]
    print(header)
    print(student)


