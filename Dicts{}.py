Python 3.14.10 (tags/v3.14.10:b703b2c, Oct 25 2026, 17:36:52) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
##dict{}
a={"year":2026,"Month":"December","Date":4}
a
{'year': 2026, 'Month': 'December', 'Date': 4}
type(a)
<class 'dict'>
b={"year","Month","Date"}
type(b)
<class 'set'>
type(a)
<class 'dict'>
a
{'year': 2026, 'Month': 'December', 'Date': 4}
a.keys()
dict_keys(['year', 'Month', 'Date'])
a.values()
dict_values([2026, 'December', 4])
a.items()
dict_items([('year', 2026), ('Month', 'December'), ('Date', 4)])

##keys,values,items

###update()
a={"Hotel":"Andhras Resturant","Soup":"Corn","Staters":"Chicken lollypop"}
a.update({"Biriyani":"Mixed biriyani"})
a
{'Hotel': 'Andhras Resturant', 'Soup': 'Corn', 'Staters': 'Chicken lollypop', 'Biriyani': 'Mixed biriyani'}

a.update({"Drink":"Sprit"},{"Desert":"Ice cream"})
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a.update({"Drink":"Sprit"},{"Desert":"Ice cream"})
TypeError: update expected at most 1 argument, got 2
a.update({"Drink":"Sprit","Desert":"Ice cream"})
a
{'Hotel': 'Andhras Resturant', 'Soup': 'Corn', 'Staters': 'Chicken lollypop', 'Biriyani': 'Mixed biriyani', 'Drink': 'Sprit', 'Desert': 'Ice cream'}
a
{'Hotel': 'Andhras Resturant', 'Soup': 'Corn', 'Staters': 'Chicken lollypop', 'Biriyani': 'Mixed biriyani', 'Drink': 'Sprit', 'Desert': 'Ice cream'}

##setdefault
a={"time":5,"hours":2}
a
{'time': 5, 'hours': 2}
a.setdefault({"min":6})
Traceback (most recent call last):
  File "<pyshell#28>", line 1, in <module>
    a.setdefault({"min":6})
TypeError: cannot use 'dict' as a dict key (unhashable type: 'dict')
a.setdefault("min",6)
6
a
{'time': 5, 'hours': 2, 'min': 6}
KeyboardInterrupt
a.setdefault("dob",)
a
{'time': 5, 'hours': 2, 'min': 6, 'dob': None}
a.setdefault("min",9)
6
a
{'time': 5, 'hours': 2, 'min': 6, 'dob': None}

##Pop()
a.setdefault("hr",12,39)
Traceback (most recent call last):
  File "<pyshell#37>", line 1, in <module>
    a.setdefault("hr",12,39)
TypeError: setdefault expected at most 2 arguments, got 3
a.setdefault("Hello","haii")
'haii'
a
{'time': 5, 'hours': 2, 'min': 6, 'dob': None, 'Hello': 'haii'}
a
{'time': 5, 'hours': 2, 'min': 6, 'dob': None, 'Hello': 'haii'}


###pop()
a={"Name":"Likhita","Age":22,"City":"Rajahmundry"}
a.pop("Age")
22
a
{'Name': 'Likhita', 'City': 'Rajahmundry'}
a.pop("Likhita")
Traceback (most recent call last):
  File "<pyshell#47>", line 1, in <module>
    a.pop("Likhita")
KeyError: 'Likhita'
a.pop(1)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    a.pop(1)
KeyError: 1
a.pop("City")
'Rajahmundry'
a
{'Name': 'Likhita'}


###Popitem()

a={"Name":"Likhita","Age":22,"City":"Rajahmundry"}
a.pop()
Traceback (most recent call last):
  File "<pyshell#56>", line 1, in <module>
    a.pop()
TypeError: pop expected at least 1 argument, got 0


###popitem()

b={"Name":"Likhita","Age":22,"City":"Rajahmundry"}
b.popitem()
('City', 'Rajahmundry')
b.popitem("Age")
Traceback (most recent call last):
  File "<pyshell#63>", line 1, in <module>
    b.popitem("Age")
TypeError: dict.popitem() takes no arguments (1 given)
b.popitem(1)
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    b.popitem(1)
TypeError: dict.popitem() takes no arguments (1 given)

a={}
type(a)
<class 'dict'>

b=set()
type(b)
<class 'set'>


a
{}

a={"Name":"Likhita","Age":22,"City":"Rajahmundry"}
a.get("Name")
'Likhita'
a
{'Name': 'Likhita', 'Age': 22, 'City': 'Rajahmundry'}
a.get()
Traceback (most recent call last):
  File "<pyshell#78>", line 1, in <module>
    a.get()
TypeError: get expected at least 1 argument, got 0
a["Name"]
'Likhita'
a.get("Roll")

a
{'Name': 'Likhita', 'Age': 22, 'City': 'Rajahmundry'}
a.copy()
{'Name': 'Likhita', 'Age': 22, 'City': 'Rajahmundry'}
##copy-shallow copy

##clear
a
{'Name': 'Likhita', 'Age': 22, 'City': 'Rajahmundry'}
a.clear()
a
{}

a
{}


###Do's and Dont's


a={"Name":"Likhi","Jeswi","Dharani","Mahi","Prani"}
SyntaxError: ':' expected after dictionary key


a
{}
a={"Name":["Likhi","Jeswi","Dharani","Mahi","Prani"]}
a
{'Name': ['Likhi', 'Jeswi', 'Dharani', 'Mahi', 'Prani']}

a={"Name":["Likhi","Jeswi","Dharani","Mahi","Prani"],"Cities":["Rjy","Vij","Brm","Tpg"]}
a
{'Name': ['Likhi', 'Jeswi', 'Dharani', 'Mahi', 'Prani'], 'Cities': ['Rjy', 'Vij', 'Brm', 'Tpg']}
a.keys()
dict_keys(['Name', 'Cities'])
a.values()
dict_values([['Likhi', 'Jeswi', 'Dharani', 'Mahi', 'Prani'], ['Rjy', 'Vij', 'Brm', 'Tpg']])
a.items()
dict_items([('Name', ['Likhi', 'Jeswi', 'Dharani', 'Mahi', 'Prani']), ('Cities', ['Rjy', 'Vij', 'Brm', 'Tpg'])])

a
{'Name': ['Likhi', 'Jeswi', 'Dharani', 'Mahi', 'Prani'], 'Cities': ['Rjy', 'Vij', 'Brm', 'Tpg']}


a={"Name":"Likhita","year":2026,"Name":"Jeswi"}
a
{'Name': 'Jeswi', 'year': 2026}
a
{'Name': 'Jeswi', 'year': 2026}

a={"Name1":"Likhita","year":2026,"Name2":"Likhita"}
a
{'Name1': 'Likhita', 'year': 2026, 'Name2': 'Likhita'}
a.keys()
dict_keys(['Name1', 'year', 'Name2'])
a.values()
dict_values(['Likhita', 2026, 'Likhita'])


## len ,Count
a
{'Name1': 'Likhita', 'year': 2026, 'Name2': 'Likhita'}
a.len()
Traceback (most recent call last):
  File "<pyshell#124>", line 1, in <module>
    a.len()
AttributeError: 'dict' object has no attribute 'len'
>>> len(a)
3
>>> 
>>> count("Name")
Traceback (most recent call last):
  File "<pyshell#127>", line 1, in <module>
    count("Name")
NameError: name 'count' is not defined. Did you mean: 'round'?
>>> a.count("Name")
Traceback (most recent call last):
  File "<pyshell#128>", line 1, in <module>
    a.count("Name")
AttributeError: 'dict' object has no attribute 'count'
>>> 
>>> a.index("year")
Traceback (most recent call last):
  File "<pyshell#130>", line 1, in <module>
    a.index("year")
AttributeError: 'dict' object has no attribute 'index'
>>> 
>>> 

>>> ##dict has no count and index
>>> dict
<class 'dict'>
>>> a={}
>>> type(a)
<class 'dict'>
