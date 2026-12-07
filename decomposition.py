'''
Decomposition means breaking a big problem into smaller problems, 
solving each one with its own function, then combining them.
"Decompose" means to break down.


3. Decompose a problem: a teacher wants a program that:

takes a list of scores, removes any invalid ones (below 0 or above 100), calculates the 
average of the valid scores, and says "Class passed" if the average is 50 or more, 
otherwise "Class needs help".

Do it in this order:

First, write your plan as a table (function name | input | output), like Step 3. Send me the plan before writing code.
Then write each function and test it.
Finally, combine them in one class_report(scores) function.

get_valid_scores()
average_score()
is_passed()
'''

#get valid score (local variable)
# def get_valid_scores(scores):
#     return [score for score in scores if 0 <= score <= 100]
# result = get_valid_scores([45, 78, 90, -5, 67, 150, 52])
# print(result)

# def average_score(scores):
#     return sum(scores) / len(scores) 
# result = average_score([45, 78, 90, 67, 52])
# print(result)

# def is_passed(average):
#     if average >= 50:
#         return "Class passed"
#     else:
#         return "Class needs help"
# print(is_passed(66.4))

# def class_report(scores):
#     valid_scores = get_valid_scores(scores)
#     average = average_score(valid_scores)
#     return is_passed(average)
# print(class_report([45, 78, 90, -5, 67, 150, 52]))


'''
Big job: "Print a student's report: average of their scores and their grade."

That's too much to think about at once, so split it:

Job 1: work out the average
Job 2: turn the average into a grade
Job 3: put it together and print the report
'''

def calculate_average(scores):
    return sum(scores) // len(scores)

def student_average_grade(average):
    if average >= 70:
        return 'A'
    elif average >= 50:
        return 'C'
    else:
        return 'F'

def student_report(name, scores):
    average = calculate_average(scores)
    grade = student_average_grade(average)
    print(f'name:{name}, Average: {average}, Grade: {grade},')
    
student_report('ada', [45, 50, 60, 70, 80, 90])



'''
greater than or equal to operator means that
the value on the left is either greater than or equal to the value on the right.
'''