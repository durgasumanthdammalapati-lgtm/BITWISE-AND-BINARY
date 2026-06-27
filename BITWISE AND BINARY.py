Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#BITWISE OPERATORS

a&b
Traceback (most recent call last):
  File "<pyshell#2>", line 1, in <module>
    a&b
NameError: name 'a' is not defined
calculation of the &  binary key word (bin)
SyntaxError: invalid syntax

a&b
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    a&b
NameError: name 'a' is not defined
a=2
b=5
a&b
0
a=5
b=7
a&b
5
bin(2)
'0b10'
bin(3)
'0b11'
bin(5)
'0b101'

#BINARY TABLE
0 -> 0 0 0 0
SyntaxError: invalid syntax
1 -> 0 0 0 1
SyntaxError: invalid syntax
2 -> 0 0 1 0
SyntaxError: invalid syntax

#"OR" DEFINED BY "|"
a=3
b=6
a|b
7
a=5
b=3
a|b
7
a=9
b=6
a|b
15

#AND IT IS DEFINED BY "~"(NEGOTIATION)

#EXAMPLE
a=5
-(a+1)
-6
~a
-6
a=9
-(a-1)
-8
~a
-10

#XOR IT IS DEFINED BY "^" SYMBOL
a=3
b=5
a^b
6
a=7
b=9
a^b
14
a=6
b=5
a^b
3

#LEFT SHIFT IT IS DEFINED BY "<<"
a=3
b=5
a<<b
96
a=3
a<<2
12
b=4
b<<3
32
a=3
a<<5
96

#RIGHT SHIFT IT IS DEFINED BY ">>"
a=5
a>>2
1
a=3
a>>2
0
a=6
a>>7
0
a=30
a>>2
7

#NEW CONCEPT("INDEXING")

#THERE ARE TWO TYPES OF INDEXING
#POSITIVE INDEXING
#NEGATIVE INDEXING

a="VIJAYAWADA"
a[3]
'A'
a[1]
'I'
a[0]
'V'
a[2]
'J'
a[4]
'Y'
a[5]
'A'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'VIJAYA'
a[1]+1
Traceback (most recent call last):
  File "<pyshell#90>", line 1, in <module>
    a[1]+1
TypeError: can only concatenate str (not "int") to str
a[0-4]
'W'

a="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[5]+a[6]
'in'
a[1]
' '
a[1]+a[4]
'  '

#
#
a="i am learning python course"
a="i am learning python course"
a[14]+a[15]+a[16]+a[17]+a[18]+a[19]
'python'
a[6]+a[7]+a[8]+a[9]+a[10]
'earni'
>>> a[5]+a[6]+a[7]+a[8]+a[9]
'learn'
>>> a[21]+a[22]+a[23]+a[24]+a[25]
'cours'
>>> KeyboardInterrupt
>>> 
>>> a[21]+a[22]+a[23]+a[24]+a[25]+a[26]
'course'
>>> 
>>> time is very precious
SyntaxError: invalid syntax
>>> a="time is very precious"
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
'precious'
>>> a[8]+a[9]+a[10]+a[11]
'very'
>>> a[0]+a[1]+a[2]+a[3]
'time'
>>> 
>>> #NEGATIVE INDEXING
>>> 
>>> a"simple is better than complex"
SyntaxError: invalid syntax
>>> a="simple is better than complex"
>>> a[-24]+a[-25]+a[-26]+a[-27]+a[-28]
'elpmi'
>>> a[-29]+a[-28]+a[-27]+a[-26]+a[-25]+[-24]
Traceback (most recent call last):
  File "<pyshell#121>", line 1, in <module>
    a[-29]+a[-28]+a[-27]+a[-26]+a[-25]+[-24]
TypeError: can only concatenate str (not "list") to str
>>> 
>>> a[-29]+a[-28]+a[-27]+a[-26]+a[-25]+a[-24]
'simple'
>>> a[-12]+a[-11]+a[-10]+a[-9]
'than'
>>> a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'omplex'
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'complex'
>>> 
>>> a="i love gaming"
>>> a="i love gaming"
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
' gaming'
