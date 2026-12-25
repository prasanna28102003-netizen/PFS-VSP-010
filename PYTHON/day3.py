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
