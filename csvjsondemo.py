import json

#writing with json
# data={'name':'Goodness', "country":'Nigeria'}

# with open("output.json", 'w') as file:
#     json.dump(data, file, indent=4)
#reading with json
# with open('output.json', "r") as file:
#     data = json.load(file)
#     print(data)
import csv
#writing with csv

# row=[
#     ["name","Goodness"],
#     ['country',"Nigeria"]
#     ]
# with open('output.csv',"w") as file:
#     writer = csv.writer(file)
#     writer.writerows(row)


#data in form of dictionary
# data=[
#     {"name":"Goodness","age":30},
#     {"name":"robert", "age":25}
# ]
# with open('output.csv',"w") as file:
#     fieldname=['name', 'age']
#     writer = csv.DictWriter(file, fieldnames=fieldname)
#     writer.writeheader()
#     writer.writerows(data)

#csv reader
# with open('output.csv',"r") as file:
#     reader = csv.DictReader(file)
#     for row in reader:
#         print(row['name'],row['age'])

#converting csv file to json file
# with open('output.csv',"r") as csvfile:
#     reader = csv.DictReader(csvfile)
#     row=list(reader)
# with open("converted.json", 'w') as jsonfile:
#     writer=json.dump(row, jsonfile, indent=4)

# file = open('file.json','w')
# file.write('hello world')
# file.close()

# file= open('file.json','r')
# content = file.read()
# file.close()
# print(content)

# with open('new.json','w') as file:
#     file.write('hello world')

# with open('new.json','r') as file:
#     content = file.read()
#     print(content)

lst=[1,2,3,4,5]
with open("new.json", 'w') as file:
    file.write(str(lst))

with open('new.json','r') as file:
    content=file.read()
    print(content)
    print(type(content))
    print(content[0])