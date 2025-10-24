#
# variables are used to store data values
x=5 #integer 
y=3.14 #float
name = "David" #string 
is_student = True #boolean
#a letter is a list of characters
# quotation marks 
is_student = True #boolean True or False
#Print the values of the variables 
print(x)
print(y)
print(name)
print(is_student)
#place in sentence without f-strings
print("my name is "+ name + ",i am "+ str (x) +"years old.")
#the plus sign (+) is used to concatemate strings
#str(x) converts the integer x to a string 
#type() function returns the type of a variable 
print(type(x)) # <class 'int'>
print(type(y)) # <class 'float'>
print(type(name)) # <class 'str'>
print(type(is_student)) # <class 'bool'>
#lets make a new set of variables to practice 
a=10 
b=2.5
c="bob"
d=False
print(str(c)+" had "+str (a)+" dollars and " +str(b) + " quarters. This was " +str(d))
#print the values of the new variables in a practice
#using concatenation 
#using the f-string method
print(f"{c} bob had {a}, dollars and {b} quarters. This statement was {d}" )
