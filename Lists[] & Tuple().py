Python 3.14.10 (tags/v3.14.10:b703b2c, Oct 25 2026, 17:36:52) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
##List[]
a=[4,"6.9","Likhi",6+8j,True,False]
a
[4, '6.9', 'Likhi', (6+8j), True, False]
#orderd and mutable
#can pass any kind of data
a
[4, '6.9', 'Likhi', (6+8j), True, False]
type(a)
<class 'list'>
b=5.6
type(b)
<class 'float'>
b=[5.6]
type(b)
<class 'list'>

#indexing in list
a
[4, '6.9', 'Likhi', (6+8j), True, False]
a.index(4)
0
a.index(2)
Traceback (most recent call last):
  File "<pyshell#15>", line 1, in <module>
    a.index(2)
ValueError: list.index(x): x not in list
a.index(2)
Traceback (most recent call last):
  File "<pyshell#16>", line 1, in <module>
    a.index(2)
ValueError: list.index(x): x not in list
a.index(4)
0
a.index("Likhi")
2
a.index(True)
4

##Slicing in list
a
[4, '6.9', 'Likhi', (6+8j), True, False]
a[2:4:]
['Likhi', (6+8j)]
a[::-1]
[False, True, (6+8j), 'Likhi', '6.9', 4]

##updating

f=["Apple","Banana","Orange","Grapes"]
f[4]="Pine apple"
Traceback (most recent call last):
  File "<pyshell#29>", line 1, in <module>
    f[4]="Pine apple"
IndexError: list assignment index out of range
f[3]="Pine apple"
f
['Apple', 'Banana', 'Orange', 'Pine apple']

##Adding items in list

# append()-can add one item at end of the list
f
['Apple', 'Banana', 'Orange', 'Pine apple']
f.append("Water melon")
f
['Apple', 'Banana', 'Orange', 'Pine apple', 'Water melon']


c=["vij" ,"rjy" ,"Hyd"]
c.append("Kkd")
c
['vij', 'rjy', 'Hyd', 'Kkd']
c.append("kmm","Bvrm")
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    c.append("kmm","Bvrm")
TypeError: list.append() takes exactly one argument (2 given)
c.append(["kmm","Bvrm"])
c
['vij', 'rjy', 'Hyd', 'Kkd', ['kmm', 'Bvrm']]
# in append if give multiple item , it gives in other seperate []
# if we add 2 or more then it gives like other list present inside the list.so we should not use to add 2 or more elements.

### Extend() - here we can add more than 2 elements to list.
a
[4, '6.9', 'Likhi', (6+8j), True, False]
c
['vij', 'rjy', 'Hyd', 'Kkd', ['kmm', 'Bvrm']]

KeyboardInterrupt
c=["vij" ,"rjy" ,"Hyd"]
c.extend("Bvrm","kkd","kmm")
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    c.extend("Bvrm","kkd","kmm")
TypeError: list.extend() takes exactly one argument (3 given)
c.extend(["Bvrm","kkd","kmm"])
c
['vij', 'rjy', 'Hyd', 'Bvrm', 'kkd', 'kmm']
###insert()- we can  add in  any the position ,by declaring its position and added new element
c
['vij', 'rjy', 'Hyd', 'Bvrm', 'kkd', 'kmm']
c.insert(4,"Banglore")
c
['vij', 'rjy', 'Hyd', 'Bvrm', 'Banglore', 'kkd', 'kmm']
a.index("rjy")
Traceback (most recent call last):
  File "<pyshell#62>", line 1, in <module>
    a.index("rjy")
ValueError: list.index(x): x not in list
c.index("rjy")
1
c.fing("rjy")
Traceback (most recent call last):
  File "<pyshell#64>", line 1, in <module>
    c.fing("rjy")
AttributeError: 'list' object has no attribute 'fing'
c.find("rjy")
Traceback (most recent call last):
  File "<pyshell#65>", line 1, in <module>
    c.find("rjy")
AttributeError: 'list' object has no attribute 'find'


##Sort() returns in assending order
a=[10,30,50,60,20,40]
a
[10, 30, 50, 60, 20, 40]
a.sort()
a
[10, 20, 30, 40, 50, 60]

b=["violet","Pruple","blue","Orange","pink"]
b.sort()
b
['Orange', 'Pruple', 'blue', 'pink', 'violet']
b=["Violet","Pruple","Blue","Orange","Pink"]
b
['Violet', 'Pruple', 'Blue', 'Orange', 'Pink']
s=["Green","Blue","Pink","Black"]
s
['Green', 'Blue', 'Pink', 'Black']
s.sort()
s
['Black', 'Blue', 'Green', 'Pink']
b.sort()
b
['Blue', 'Orange', 'Pink', 'Pruple', 'Violet']

###Reverse()- the list prints from last element in reverse
a
[10, 20, 30, 40, 50, 60]
a.reverse()
a
[60, 50, 40, 30, 20, 10]
b.reverse()
b
['Violet', 'Pruple', 'Pink', 'Orange', 'Blue']


## Deleting items
# pop()
a=["code","codegnan","Data Analytics","Python","Traniee"]
a
['code', 'codegnan', 'Data Analytics', 'Python', 'Traniee']
a.pop(0)
'code'
a
['codegnan', 'Data Analytics', 'Python', 'Traniee']
a.pop()
'Traniee'
a
['codegnan', 'Data Analytics', 'Python']

#Remove
a
['codegnan', 'Data Analytics', 'Python']
a.remove(0)
Traceback (most recent call last):
  File "<pyshell#105>", line 1, in <module>
    a.remove(0)
ValueError: list.remove(x): x not in list
a.remove("codegnan")
a
['Data Analytics', 'Python']
a=[50,40,30,20,10]
a.pop()
10
a.remove(50)
a
[40, 30, 20]
a
[40, 30, 20]
a.clear()
a
[]
a
[]
###clear above one

## del
a=[12,13,14,15]
a.del(13)
SyntaxError: invalid syntax
a.del(1)
SyntaxError: invalid syntax
del a(13)
SyntaxError: cannot delete function call
del a(1)
SyntaxError: cannot delete function call
del a[1]
a
[12, 14, 15]
del a[14]
Traceback (most recent call last):
  File "<pyshell#126>", line 1, in <module>
    del a[14]
IndexError: list assignment index out of range

##copy
##shallow copy
x=["hai","Hello","Heyy"]
a.copy()
[12, 14, 15]
x.copy()
['hai', 'Hello', 'Heyy']
y=x.copy()
y
['hai', 'Hello', 'Heyy']
x
['hai', 'Hello', 'Heyy']
t=x
t
['hai', 'Hello', 'Heyy']

## len()

len(t)
3
## count()
y.count("Hello")
1
y.append("Hello")
y
['hai', 'Hello', 'Heyy', 'Hello']
y.count("Hello")
2

##########################################

##### Tupless

tup=[6,9.9,"Likhi",5+8j,True,False]
tup
[6, 9.9, 'Likhi', (5+8j), True, False]
######
tup=(6,9.9,"Likhi",5+9j,True,False)
a
[12, 14, 15]
tup
(6, 9.9, 'Likhi', (5+9j), True, False)
type(a)
<class 'list'>
>>> type(tup)
<class 'tuple'>
>>> ###len()
>>> len(tup)
6
>>> tup.count(6)
1
>>> tup[3]
(5+9j)
>>> tup[3:]
((5+9j), True, False)
>>> tup[::-1]
(False, True, (5+9j), 'Likhi', 9.9, 6)
>>> tup[1:]
(9.9, 'Likhi', (5+9j), True, False)
>>> tup.index(False)
5
>>> tup.index(True)
4
>>> tup[2]
'Likhi'
>>> t=(11,22,33,44,11,33,11,333,111,11,55,66,11)
>>> t.count(11)
5
>>> t.count(33)
2
>>> len(t)
13
