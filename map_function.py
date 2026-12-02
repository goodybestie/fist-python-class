#map function
#it applies a function to all the items in list (or any other iterable).
'''
The map() function applies a given function to all items in
an input ist (or any other iterable) and returns a map object (an iterator).
this is particularly useful for transforming data
in a list comprehensively.
'''

#map multiples iterables together and returns a list of tuples

number_list1 = [1, 2, 3, 4, 5]
number_list2 = [10, 20, 30, 40, 50]

print(list(map(lambda x, y: x + y, number_list1, number_list2)))

#map convert list of strings to list of integers
string_list = ['1', '2', '3', '4', '5']
print(list(map(int, string_list)))

#map convert words to uppercase
words = ['hello', 'world', 'python', 'lambda']
# print(list(map(lambda word: word.upper(), words)))
print(list(map(str.upper, words)))

'''
conclusion
The map() function is a powerful tool for applying a function to each item in an iterable,
allowing for concise and efficient data transformations.
map can be used with regular functions, lambda
and even multiple iterables. It is commonly used in data processing and functional programming paradigms.
paradigm means a typical example or pattern of something.
 In programming, it refers to a style or approach to writing code.
'''
