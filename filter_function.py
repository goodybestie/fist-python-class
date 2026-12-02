'''
filter function
The filter() function constructs an iterator from elements of an iterable for which a function returns True.
It is used to filter out items from a list(or any other iterable) based on a condition.
The filter() function takes two arguments: a function and an iterable.
'''

number_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

def is_even(num):
    return num % 2 == 0
print(is_even(4))

print(list(filter(is_even, number_list)))

#filter using lambda function
print(list(filter(lambda num: num % 2 == 0, number_list)))

#filter with a lambda and multiple conditions
print(list(filter(lambda num: num % 2 == 0 and num > 5, number_list)))

#filter to check if age is greater than 25 in dictionary 
def age_greater_than_25(person):
    return person['age'] > 25


persons = [
    {'name': 'Alice', 'age': 30},
    {'name': 'Bob', 'age': 20},
    {'name': 'Charlie', 'age': 35},
    {'name': 'David', 'age': 22}
]
print(list(filter(age_greater_than_25, persons)))