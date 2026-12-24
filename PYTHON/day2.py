"""
Tokens -> tokens are the building blocks for a Script..
Keywords,Literals,Identifiers,Punctuators,Variables,Operators...

Keywords ----> keywords are the reserved words in python
There are 35 keywords in python, which have their own meaning..
if,else,for,while,True,False,None etc...
All Keywords are lowercase except True,False,None..

Variables --> it is a storage placeholder.is a namedmemory location....
which holds the value...
We can even use underscore as a variable, we can start with upercase,lowercase
but we cannot start with a number, we also cannot have spaces in between
Name = "Sai Prasanna"
Place ="Vizag"
Batch ="PFS-VSP-10"
Age = 23
print(Name)
print(Age)
#print(Siri  #it raises Syntax Error as we didnot close the brace
print(Place)
#print(Siri)
#print(Batch) #NameError as we have given caps --> Python is Case-Sensitive
#1Batch = 'PFS' #you cannot use symbols
#@Batch = 'PFS'
email_id = 'prasanna28102003@gmail.com' #we use underscores to combine multiple words.
#Snake Case conventions
print(email_id)
_ =10 #underscore as a temporary variable.
print(_)
#True = 45 #cannot use keywords as variable names 
#print(True)
#Multiassignment of variables
a=20
a,b = 'a', 'codegnan'
#print(b)
#print(a)
#a,b =10,4,'poll' #ValueError
#print(a)
#a,b =b,a;print(a)
#print(b)
a,b,c,d =9,4.5,'codegnan',True
print(d)
#a,b,c,d =9,4.5,'codegnan',true #raises NameError
#print(d)
"""

#Identifiers -->Names given to variables, functions, classes, modules.....
#They also follow the rules of variables.....
a,b,c ="Sai",23,9
print(a)
