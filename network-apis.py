'''
1. What Network APIs are.
2. What HTTP is and how it works.
3. Making HTTP requests using Python.
4. Understanding HTTP status codes.
5. Converting JSON responses into Python dictionaries.
6. Handling missing keys in API responses.
7. Understanding HTML error pages versus JSON responses.
'''

'''
Definition of Network APIs
A Network API is an interface that allows two different software 
applications to communicate with each other over a network.


What is HTTPs and how it works
HTTP stands for Hypertext Transfer Protocol.

HTTP is a communication protocol that defines how information is requested and transferred between
clients and servers over a network.

A protocol is simply a set of rules that devices and applications follow when communicating.

When you visit a website, your browser communicates with a web server using HTTP or its secure version, HTTPS.

When your Python application communicates with an API, it can also use HTTP or HTTPS.


HTTP methods
HTTP has different methods that describe the action your application wants to perform.

Method	                        Purpose
GET	                            Retrieve information
POST	                        Send or create information
PUT	                            Replace existing information
PATCH	                        Update part of existing information
DELETE	                        Delete information

What is a Public API?
A public API is an API made available for external developers and applications to use.

Some public APIs require an API key, while others allow developers to make requests without authentication.

An API key is a unique credential used by an API provider to identify and authorize an application.



What is the Python Requests Library?
Python has a library called requests that makes it easier to send HTTP requests to external servers.

Instead of manually handling the low-level details of HTTP communication, 
the requests library provides simple functions for communicating with APIs.

'''

import requests

response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
print(response)

'''
This sends an HTTP GET request to the API endpoint.

An endpoint is a specific URL where an API provides a particular resource or functionality.

The endpoint requests post number 1.

https://jsonplaceholder.typicode.com/posts/1

Important: response is not yet the actual post data.
It is a response object containing information about the server's response, 
including the status code, headers, and body.

Code	Meaning	                            Whose fault?
200	    OK, here's your data ✅	             —
404	   Not Found:that thing doesn't exist	yours (wrong address)
401	   Unauthorized: you need a key/login	yours
500	   Server Error: the website broke	    theirs
'''

data = requests.get('https://jsonplaceholder.typicode.com/users/999')
print(data.status_code)


'''
201 – Created
This means the request was successful and a new resource was created.

It is commonly returned after a successful POST request.
301 and 302 – Redirect
These indicate that the requested resource has been redirected to another URL.
400 – Bad Request
Client error
This means the server cannot process the request because something about it is invalid.

For example, you may have sent incorrect parameters or malformed data.
401 – Unauthorized
This means the request lacks valid authentication credentials.

For example, an API may require an API key, but you did not provide one.
403 – Forbidden
This means the server understands the request but refuses to authorize access.
404 – Not Found
This means the requested resource could not be found.
500 – Internal Server Error
Server error
This means something went wrong on the server while processing your request.
503 – Service Unavailable
This means the server is temporarily unable to handle the request.

It may be overloaded or undergoing maintenance.


Understanding JSON Responses
When you communicate with an API, the server needs a way to send information back to your application.

One of the most common formats used by APIs is JSON.

JSON stands for JavaScript Object Notation.

JSON is a lightweight data format used to store and exchange information between applications.

json convert data into into a python object
'''

import json

response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
data = response.json()
print(data)

'''
response

This is a Response object provided by the requests library.

It contains:
- HTTP status code.
- Response headers.
- Response body.
- Other request information.
data

This is the Python object created by decoding the JSON response.

For a JSON object, it becomes a Python dictionary.

For a JSON array, it becomes a Python list.
'''

response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
data = response.json()
print(data)
print('Title:', data['title'])
print('body:', data['body'])

import requests

response = requests.get(
    "https://example.com"
)

data = response.json()

print(data)


print(response.headers.get("Content-Type"))

import requests

response = requests.get(
    "https://jsonplaceholder.typicode.com/posts/1"
)

content_type = response.headers.get("Content-Type", "")

if "application/json" in content_type:
    data = response.json()
    print(data)

else:
    print("The server did not return JSON.")