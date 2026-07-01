Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#string Methods
#length
a="python"
len(a)
6
b="python Course"
len(b)
13
#count
a="my name is rajesh"
a.count("e")
2
b="Banana"
b.count("a")
3
c="twinkle twinkle little star"
c.count("twinkle")
2
c.count("l")
4
#find a string
a="code"
a.find("d")
2
a.find("o")
1
b="hello"
b.find("l")
2
b[2:4]
'll'
#escape sequences
#\n-> new line
#\t-> tab space

a="name\nmobile\tmailid\nclg
SyntaxError: unterminated string literal (detected at line 1)
a="name\nmobile\tmailid\nclg"
print(a)
name
mobile	mailid
clg
b="name:rajesh\nmobile:9989240499\tmailid:rajesh@mail.com:\nclg:Amm"
print(b)
name:rajesh
mobile:9989240499	mailid:rajesh@mail.com:
clg:Amm
#replace
a="wait until you succeed"
a.replace("wait","work")
'work until you succeed'
b="wait wait is until you succeed"
b.replace("wait","work")
'work work is until you succeed'
b.repalce("wait","work",2)
Traceback (most recent call last):
  File "<pyshell#34>", line 1, in <module>
    b.repalce("wait","work",2)
AttributeError: 'str' object has no attribute 'repalce'. Did you mean: 'replace'?
b.repalce("wait","work",1)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    b.repalce("wait","work",1)
AttributeError: 'str' object has no attribute 'repalce'. Did you mean: 'replace'?
#upper
a="rajesh"
a.upper()
'RAJESH'
#lower
a="RAJESH"
a.lower()
'rajesh'
b="python"
b.capitalize()
'Python'
a="python course"
a.title()
'Python Course'
b="i am in a class"
b.title()
'I Am In A Class'
a="java"
a.isalpha()
True
a.isupper()
False
b="1234"
b.isdigit()
True
b.isupper()
False
c="rajesh123"
c.isalnum()
True
c.isdigit()
False
a="hello python"
a.startswith(h)
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    a.startswith(h)
NameError: name 'h' is not defined
a.startswith("h")
True
a.endswith("n")
True
#strips
#lstrip #rstrip
a="   rajesh    "
a.strip()
'rajesh'
a.lstrip()
'rajesh    '
a.rstrip()
'   rajesh'
#spilt
a="python Java C C++"
a.strip()
'python Java C C++'
#join
a="vij hyd vzg"
"".join()
Traceback (most recent call last):
  File "<pyshell#72>", line 1, in <module>
    "".join()
TypeError: str.join() takes exactly one argument (0 given)
"".join(a)
'vij hyd vzg'
" ".join(a)
'v i j   h y d   v z g'
"l".join(a)
'vliljl lhlyldl lvlzlg'
#concatenation
fname="rajesh"
lname="kangati"
>>> print(fname+""+lname)
rajeshkangati
>>> print(fname+" "+lname)
rajesh kangati
>>> print(fname+title()+lname+title())
Traceback (most recent call last):
  File "<pyshell#81>", line 1, in <module>
    print(fname+title()+lname+title())
NameError: name 'title' is not defined. Did you mean: 'tuple'?
>>> print(fname.title()+" "+lname.title)
Traceback (most recent call last):
  File "<pyshell#82>", line 1, in <module>
    print(fname.title()+" "+lname.title)
TypeError: can only concatenate str (not "builtin_function_or_method") to str
>>> print(fname.title()+" "+lname.title())
Rajesh Kangati
>>> print(fname+" "+lname).title())
SyntaxError: unmatched ')'
>>> print((fname+" "+lname).title())
Rajesh Kangati
>>> #formatting
>>> a=4
>>> b=5
>>> print(a+b)
9
>>> print("the sum of",a+b)
the sum of 9
>>> a=vij
Traceback (most recent call last):
  File "<pyshell#91>", line 1, in <module>
    a=vij
NameError: name 'vij' is not defined
>>> x="vij"
>>> print("city is",x)
city is vij
>>> #format methods
>>> a="motu"
>>> b="patlu"
>>> print("hello",a+b)
hello motupatlu
>>> print("hello {}{}".format(a,b))
hello motupatlu
>>> print("hello {} {}".format(a,b))
hello motu patlu
>>> print("hello{} hello{}".format(a,b))
hellomotu hellopatlu
