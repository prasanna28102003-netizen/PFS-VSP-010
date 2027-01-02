'''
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


#numeric datatypes ---> int,float,complex
#boolean ----> True/False

#boolean ----> Validations and checking cases
password= True
print(type(password))

#convert the above case ----> other types ---> int,float,complex
a=int(password)
print(a)
print(type(a))
b= float(password)
c= complex(password)
print(b,c)
d= bool(password)
print(d)

#print(2+4.5+True+35+2+5j)
#int,float,bool,complex can perform arithmetic operations
print(2+3.5+True-35+2+5J)
print(True *45)
print(False * 0 +35)
#Follow BODMAS Rule ---> Brackets,Division,Multiplication,Addition,Subtraction

#Sequence types----> Lists,strings,tuples,sets,frozensets,mapping (dict)
#Sequence is a collection of objects (same/different)
#lists ---> a list is a mutable,ordered,indexed,heterogenous sequence type.
#Subjects=['mysql','python','aptitude']
#we will enclose it in square brackets, we separted by commas
subjects = ['python',2.5,'mysql',1.6,'aptitude', True] #empty list
#print(subjects)
#print(type(subjects))
#print(len(subjects)) #len() which returns the no.of items in a collection
#print(subjects[0]) #indexing starts at 0 and ends at len(obj)-1
#Mutable ----> We can modify the elements in the collection
#subjects[0] = "FASTAPI"
#print(subjects)
#Typecasting for above lists ---> int,float,complex,bool
#a=int(subjects)
#print(a)
#b=float(subjects)
#print(b)
#c=complex(subjects)
#print(c)
d=bool(subjects)
print(d)
e=bool([])
print(e)


#Strings ----> Sequences of unicode characters, where we use single, double (quotations)
#strings are indexed,ordered,immutable sequence
name='codegnan'
place='vizag'
#place[3] = 'sai' #immutable ---->we cannot modify
#print(name)
#print(type(name))
#print(len(name))
#print(name[2])
#a=int(name)
#print(a)
#b=bool(name)
#print(b)
#c= '543'
#print(type(c))
#print(len(c))
#print(float(name))
#print(int('1456')) #3conversion of numeric string
c='12.45'
d=float(c)
#print(d)
#print(type(d))
e=[1,2,4]
f=str(e)
print(f)
print(len(f)) #every char is mapping into index

#Tuples ----> It is an indexed, ordered, immutable sequence, we use parenthesis
#to denote the data... (coordinates,directions)
data = (1,2.5,'codegnan')
print(data)
print(type(data))
print(len(data))
print(data[1])
#data[1] ='sai' #it raises typeerror
#convert to int,float,bool,str,list
b=bool(data)
print(b)
print(type(b))
c=str(data)
print(c)
print(type(c))
d=list(data)
print(d)
print(type(d))
'''
#sets,frozensets and mapping (dictionaries)

#sets ----> A set is a multiple collection of similar or disimilar elements
#we use set(_ to create a set... when we start inserting the elements ------ {}
#by separting commas. A set is an unordered collection, mutable,unindexed
'''
data = set()
print(data)
print(len(data))
print(type(data))
data =set((1,3,4,5,2,3,4))
print(data)
print(len(data))
subjects ={'python', 'aptitude','sql'}
print(subjects)
print(type(subjects))
#Typecasting ----> set ----> int,float,bool,str,list,tuple......
#b= int(data)
#print(b)
c=bool(data)
d=str(complex(float(int(bool(set())))))
print(d)

f=list({1,4,5,6,4,5})
print(f)
print(len(f))
g=tuple({1,4,5,6,4,5})
print(g)
print(len(g))
h=str({21,23,24,25})
print(h)
print(len(h))

#frozensets -----> frozensets are immutable,unindexed,unordered,unique values
g= frozenset((1,3,4,5,4,5))
print(g)
print(type(g))
print(len(g))
#Typecasting of a frozenset -----> bool,str,set,list,tuple......
b=set(g)
print(b)
print(type(b))
#mapping objects (dictionaries) ---->ordered,mutable collection, we have
#key-value pairs , keys must be unique and indexed by keys

user = {'id':'CGVI0210',
        'name':'prashu',
        'batch':'PFS-VSP-010',
        'place':'vizag',
        'branch':'codegnan'}
print(user)
print(len(user))
print(user['name'],user['batch'])
#Typecasting for dictionary ------> bool,set,list,str,tuple,int,float,frozenset......
'''
#Comments ----> Single line comments -----> #
#Multi line comments (doc string)  ------> triple single quotes

#operators ----->operators perform operations over operands
#Arithmetic operators -----> +,-,*,/(float division), //(flooring division)
#%(modulus),**(exponential)
#Comparision operators (Relational Operators)
#Assignment operators
#Logical operators ----> and,or,not
#Identity operators-----> is,is not
#membership operators------> in, not in
#Bitwise operators
'''
price=44
quantity=2
print(price*quantity)
print(price/2) #result is always is float
print(price//2) #return result in integer
print(price%2) #returns remainder
print(price**2)

#comparision operators (Relational operators)
#<,>,<=,>=,==,!= result is always boolean

print(45>35)
price=1500;
max_price =5000
print(max_price<price)
#print("sai">35) #Typeerror
print(4%2==0) #arithmetic with comparision
print(250//10!=2)
attendance=80
daily_exam=55
ai_interview=75
placement_eligibility=True
print(attendance>=75)


#Assignment operators ----> These operators help us to assign,update the values s
#=,+=,-=,*=,/=,%=,//=,**=
x,y=9,25
x+=y #x=x+y
print(x)
print(y)
#print(x=y) #syntaxerror
#strings is a alphabetical order
name,subject ="sai","java"
print(name,subject)
name>subject
print(name)

data = "new"
subject="python"
print(data>subject) #alphabetical order
print(data<subject)
print('New'>'python')
print(ord('N'))   #ASCII values for capital letters ---->65-90
print(ord('z'))   #ASCII values of lower case ----->97-122
print(ord('0'))  #symbols,,digits
#print(ord('Sai'))

a,b=36,42
a-=b
print(a)

c,d=56,45
c*=d
print(c)

e,f=45,56
e/=f
e%=f
e//=f
e**=f
print(e)

#Logical operators -----> They rely on multiple conditions ---->and,or,not
#and ----> needs all conditions to be satisified
#or -------> any one condition to be satisified
name="codegnan"
place="vizag"
print(25>12 and name>place)
#attendance=70;daily_exam=50;project_score=65
#print(attendance>=75 and daily_exam>=70 and project_score>=75)
attendance=70;daily_exam=80;project_score=65
print(attendance>=75 and daily_exam>=70 or project_score>=75)
print(not(attendance>=75))
#Membership operators ---->check for the existance in a collection
#in,not in
student="Mar"
batch=['devi','ram','hari','kavya','siri']
print(student in batch)
print('24' in '245')  #numeric strings
print(24 in [1,2,24])
print('265' not in batch)
print('name' in {'name':'codegnan'})  #dictionary is indexed with keys
#print(24 in range(1,25)) #range is in a specific built in function

#input formatting ---> accept input from user ----> input()
name=input("enter a value:") #string
print(name)
print(type(name))
#input() function can accept any type but the result is always stored in string datatype only.
#integer input
score=int(input("enter the score:"))
print(score)

#float input
score=int(input("enter the score:"))
price=float(input("enter the price:"))
print(price)
print(score)
'''
a=int(input("enter a first number:"))
b=int(input("enter a second number:"))
print("sum=",a+b)





