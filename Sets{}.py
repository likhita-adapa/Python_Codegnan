Python 3.14.10 (tags/v3.14.10:b703b2c, Oct 25 2026, 17:36:52) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#Sets{}- Semi mutable
#semi mutable,unordered collection ,Remove duplicates
a={3,6.7,"Python",7+9j,True,False}
print(a)
{False, True, (7+9j), 3, 'Python', 6.7}
## because it is unordered list
#set

type(a)
<class 'set'>
b={6,7,8,9,2,7,6,7,8,9}
print(b)
{2, 6, 7, 8, 9}
#remove duplicates

#add
x={1,2,3,4,5,6,7,8,9}
x.add(10)
x
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
a={23.,60,40,64,89}
a.add(99)
a
{64, 99, 23.0, 40, 89, 60}
## add anywhere in the set


### issubset

y={1,2,3,4,5,6,7,8}
y1={4,5,6,7}
y.issubset(y1)
False
y1.issubset(y)
True

### issuper set()

t={20,30,40,50,60}
t1={40,50,60}
t.issuperset(t1)
True
t1.issuperset(t)
False

t={"hello","haii","heyy"}
o={"haii","heyy"}
t.issuperset(o)
True
o.issubset(t)
True

#union()
a={10,20,30,40,50}
b={10,20,60,70,80,90,100}
a.union(b)
{100, 70, 40, 10, 80, 50, 20, 90, 60, 30}
# unordered list and removed duplicates


#intersection
x={1,2,3,4,5,6,7,8}
y={80,70,60,50,5,6,60,60,7,8}
x.intersection(y)
{8, 5, 6, 7}
## both sets lo unna same values ni print chesthadhii

##Difference

a={3,4,5,6,7,8,9}
b={6,7,8,9,10,11}
a.difference(b)
{3, 4, 5}
b.difference(a)
{10, 11}

###Update()
a={20,40,60,80,100,120,140}
b={120,140,160,180,200}
a.update(b)
a
{160, 100, 40, 200, 140, 80, 20, 180, 120, 60}

b.update(a)
b
{160, 100, 200, 40, 140, 80, 180, 20, 120, 60}

##symmetric difference
#remove common values

x={5,6,7,8,9,10,20,30,40,50}
y={10,20,30,40,50,1,2,3,4}
x.symmetric_difference(y)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
y.symmetric_difference(x)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
x={20,40,44,30,50,100}
y={30,50,100,33,41,30,11}
x.symmetric_difference(y)
{33, 20, 40, 41, 11, 44}

##adding updates
a={2,3,4,5,6,7}
b={1,2,3,4,5,6}
a.difference_update(b)
a
{7}
a
{7}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6}

x={5,6,7,8,9,10}
y={1,2,3,4,5,6,7}
x.intersection_update(y)
x
{5, 6, 7}
y.intersection_update(x)
y
{5, 6, 7}
x
{5, 6, 7}
x1={5,6,7,8,9,10}
y1={1,2,3,4,5,6,7}
y1.intersection_update(x1)
y15
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    y15
NameError: name 'y15' is not defined. Did you mean: 'y1'?
y1
{5, 6, 7}


t={1,2,3,4,5}
s={4,5,6,7,8}
t.symmetric_difference_update(s)
t
{1, 2, 3, 6, 7, 8}
s.symmetric_difference_update(t)
s
{1, 2, 3, 4, 5}
t.update(6)
Traceback (most recent call last):
  File "<pyshell#110>", line 1, in <module>
    t.update(6)
TypeError: 'int' object is not iterable


##copy

a={"likhi","adapa","Jeswi","dharani","sivaram"}
a.copy()
{'Jeswi', 'adapa', 'likhi', 'dharani', 'sivaram'}

a.pop(1)
Traceback (most recent call last):
  File "<pyshell#118>", line 1, in <module>
    a.pop(1)
TypeError: set.pop() takes no arguments (1 given)
a.remove(1)
Traceback (most recent call last):
  File "<pyshell#119>", line 1, in <module>
    a.remove(1)
KeyError: 1
a.remove(2)
Traceback (most recent call last):
  File "<pyshell#120>", line 1, in <module>
    a.remove(2)
KeyError: 2
a.remove("adapa")
a
{'Jeswi', 'likhi', 'dharani', 'sivaram'}
a.pop()
'Jeswi'
a
{'likhi', 'dharani', 'sivaram'}
a.remove("dharani")
a
{'likhi', 'sivaram'}

##clear
a={3,4,5,6}
a.discard(3)
a
{4, 5, 6}
a.clear()
a
set()
b=set()
b.add(20)
b
{20}
b.add(40)
b
{40, 20}
b.add(30,50)
Traceback (most recent call last):
  File "<pyshell#139>", line 1, in <module>
    b.add(30,50)
TypeError: set.add() takes exactly one argument (2 given)
b
{40, 20}
b.add(50)
b
{40, 50, 20}
>>> b.add(40)
>>> b
{40, 50, 20}
>>> ## disjoint
>>> 
>>> h={1,2,3,4,5,6}
>>> i={4,5,6,7,8,9,10}
>>> h.isdisjoint(i)
False
>>> i.isdisjoint(h)
False
>>> 
>>> o={1,2,3,4,5}
>>> p={6,7,8,9,10}
>>> o.isdisjoint(p)
True
>>> p.isdisjoint(o)
True
>>> i.isdisjoint(o)
False
>>> ##lenght
>>> 
>>> a={20,30,40,50,70,80}
>>> len(a)
6
>>> b={20,30,40,60,20,40,50}
>>> len(b)
5
