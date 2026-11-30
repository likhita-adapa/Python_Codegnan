Python 3.14.10 (tags/v3.14.10:b703b2c, Oct 25 2026, 17:36:52) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
## String Methods
#len()
a="Python"
len(a)
6
b="Python Course"
len(b)
13
c=""
len(c)
0
d=" "
len(d)
1
x="ADAPA LIKHITA NAGA RATNA DEVI"
len(x)
29
LEN(x)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    LEN(x)
NameError: name 'LEN' is not defined. Did you mean: 'len'?

###count()
## Count num of repeated words
a="twinkle twinkle little star"
a.count("twinkle")
2
a.count("Twinkle")
0
count("twinkle")
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    count("twinkle")
NameError: name 'count' is not defined. Did you mean: 'round'?
a.count("t")
5
a.count("a")
1
a.count(" ")
3

#find()
a="Python"
a[1]
'y'
a.find("y")
1
a.find("o")
4
a.find("k")
-1
## incase if word is not present in that string it prints as -1
b="HELLO"
a.find(2)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a.find(2)
TypeError: find() argument 1 must be str, not int
a.find("L")
-1
b.find("L")
2
b[2:4]
'LL'



## Escape Sequence
#\n -> new line
#\t -> tab space

a="Name: \n Mobile no: \t mail id: \n Address"
print(a)
Name: 
 Mobile no: 	 mail id: 
 Address
a="Name: \nMobile no: \tmail id: \nAddress"
print(a)
Name: 
Mobile no: 	mail id: 
Address
a="Name:A.Likhita\nMobile no:95057****6\t mail id:Likhi@gmail.com\nAddress:Rjy"
print(a)
Name:A.Likhita
Mobile no:95057****6	 mail id:Likhi@gmail.com
Address:Rjy
x="Name: \nMobile no: \tmail id: \nAddress"
int(input(x)
    lik
    
SyntaxError: '(' was never closed
int(input(x))
Name: 
Mobile no: 	mail id: 
Address
Traceback (most recent call last):
  File "<pyshell#52>", line 1, in <module>
    int(input(x))
ValueError: invalid literal for int() with base 10: ''

##Replace

a="Wait until you succeed"
a.replace("wait","Work")
'Wait until you succeed'
b=a.replace("Wait","work")
b
'work until you succeed'

##Upper Case
a="codegnan"
a.upper()
'CODEGNAN'
b="adapa likhita naga ratna devi"
b.upper()
'ADAPA LIKHITA NAGA RATNA DEVI'
c="GOOD MORNING EVERYONE"
c.lower()
'good morning everyone'
x="i am a data analytics traniee"
x.captilize()
Traceback (most recent call last):
  File "<pyshell#69>", line 1, in <module>
    x.captilize()
AttributeError: 'str' object has no attribute 'captilize'. Did you mean: 'capitalize'?
x.tittle()
Traceback (most recent call last):
  File "<pyshell#70>", line 1, in <module>
    x.tittle()
AttributeError: 'str' object has no attribute 'tittle'. Did you mean: 'title'?
b[0].upper()
'A'
y="i am a data analytics traniee"
y.capitalize()
'I am a data analytics traniee'
y.title()
'I Am A Data Analytics Traniee'
y[7].upper()
'D'
y.find("d")
7
y.find("t")
9

##isupper,islower,isdigit, isalpha,isalnum

a="dataset"
a.isupper()
False
a.islower()
True
a.isdigit()
False
a.isalpha()
True
a.isalnum()
True

b="DATE OF BIRTH"
a.isupper()
False
a.islower()
True
b.isupper()
True
b.islower()
False
b.isalnum()
False
c="pythoncourse"
c.isalnum()
True
h=""
h="Likhi123"
h.isalnum()
True
n="12345"
n.isnum()
Traceback (most recent call last):
  File "<pyshell#100>", line 1, in <module>
    n.isnum()
AttributeError: 'str' object has no attribute 'isnum'. Did you mean: 'isalnum'?
n.isdigit()
True
h.isalpha()
False
k="Hello@@200"
k.isalnum()
False
k.isdigit()
False
k.isalpha()
False
##Special Character are not allowed even space also


##Starts with and endswith

a="java"
a.startswith(j)
Traceback (most recent call last):
  File "<pyshell#114>", line 1, in <module>
    a.startswith(j)
NameError: name 'j' is not defined
a.startswith("j")
True
a.endswith("a")
True
a.startswith("v")
False
b="HELLO ALL"
b.startswith("H")
True
b.endswith("L")
True


#Strips()
#lstrip() to remove leftside space
#rstrip() to remove rightside space
#strip() Remove on both sides

a="          Likhi        "
print(a)
          Likhi        
a.lstrip()
'Likhi        '
a.rstrip()
'          Likhi'
a.strip()
'Likhi'

#Strip
a="Python java c c++"
a.split()
['Python', 'java', 'c', 'c++']
>>> b="Likhita Data Analytics Traniee Codegnan"
>>> b.spilt()
Traceback (most recent call last):
  File "<pyshell#138>", line 1, in <module>
    b.spilt()
AttributeError: 'str' object has no attribute 'spilt'. Did you mean: 'split'?
>>> b.split()
['Likhita', 'Data', 'Analytics', 'Traniee', 'Codegnan']
>>> c="Likhita DataAnalytics Traniee Codegnan"
>>> c.split()
['Likhita', 'DataAnalytics', 'Traniee', 'Codegnan']
>>> 
>>> ##Join
>>> a="Vij","Rjy","Hyd","Kkd"
>>> "".join(a)
'VijRjyHydKkd'
>>> " ".join(a)
'Vij Rjy Hyd Kkd'
>>> "&".join(a)
'Vij&Rjy&Hyd&Kkd'
>>> "& ".join(a)
'Vij& Rjy& Hyd& Kkd'
>>> " & ".join(a)
'Vij & Rjy & Hyd & Kkd'
>>> 
>>> b="Hello"
>>> "..".join(b)
'H..e..l..l..o'
