'''
Lambda functions in python
lambda functions are small anonymous functions defined using the lambda keyword.
they can have any number of arguments but only one expressions. 
They are commonly used for short operations or as argument to higher-order functions.


Anonymous functions are functions that are defined without a name.
is basically a function without a name. It is also called a lambda function.
'''

#syntax 
lambda arguments: expression

lambda_example = lambda a, b: a + b 
print(lambda_example(2, 4))


lambda_example2 = lambda name:(name)
print(lambda_example2("Alice"))

number_list = [1, 2, 3, 4, 5]
#using lambda function to square each number in the list
squared_numbers = lambda x: x**2
print(squared_numbers(2))
print(list(map(squared_numbers, number_list)))



