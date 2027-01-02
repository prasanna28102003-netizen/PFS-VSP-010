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


#Identifiers -->Names given to variables, functions, classes, modules.....
#They also follow the rules of variables.....
a,b,c ="Sai",23,9
print(a)


#Literals,Punctuators,Operators..
#Literals ---> These are the constants assigned to a variables
name = "BTECH"
age = 25
price = 30.45
validation = True
print(price)
print(type(price)) #returns the datatype of an object
print(type(validation))

#Punctuators --> they help us in storing data -->[] , {}, ()
#[] --> Lists,() --> tuples, {} --> dictionaries and sets

#Operators --> operators perform operations over operations
#+, -, *,/,**,% (modulus), //

price =1250
discount = 0.10
tax = 0.05
bill = (price - (price*discount))
final_bill = bill + (bill*tax)
print(final_bill)


#Datatypes --> Built-in- datatypes ---> Numeric datatypes, boolean datatype
#None type, Sequences (Collections) ---> Strings, Lists, tuples,sets,dictionaries...
#(mapping)
#Python by default allows type (implict)

#Numeric ---> int,float,complex
#integer --> fixed quantities 0-9   ----> base10
age = 23
print(age)
print(type(age))

#float ---> discount,prices,temperature,pressure,humidity.....
discount = 0.5
temperature = 33.5
pressure = 1.56
rainfall = 12.5
print(rainfall)
print(type(rainfall))

i4 = 23
data =2+i4
print(data)
#To avoid name error
#complex ---> real and imaginary (a+bj)
#so i is not needed we use j
data = 2+3j
print(data)
print(type(data))

#boolean ---> validations True/False
valid = True
print(valid)
print(type(valid))

#Typecasting or typeconversion ----> converting one type to another type
#int  ---->float,complex,bool
#every built-in datatype is a built-in function.....
age = 9 
b = float(age)
print(b)
print(type(b))
c=float(2)
print(c)
d=complex(age) #complexing to complex type...
print(d)
e = bool(age)  #bool(anything) ---> true,bool(nothing) ----> false
print(e)
print(type(e))
"""
#Float -----> int, complex , bool
temperature = 20.8
c = int(temperature)
print(c)
print(type(c))
d = complex(temperature)
print(d)
print(type(d))
e = bool(temperature)
print(e)
print(type(e))

#Bool -----> int,float,complex
cost = False
c = int(cost)
print(c)
print(type(c))
d = float(cost)
print(d)
print(type(d))
e = complex(cost)
print(e)
print(type(e))

#Complex ----> int,float,bool
gender =10+18j
c = int(gender.real)
print(c)
print(type(c))
d = float(gender.real)
print(d)
print(type(d))
e = bool(gender.real)
print(e)
print(type(e))
