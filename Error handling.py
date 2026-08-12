#Error Handling
#ZeroDivisionError:
'''try:
    result=10/0
except ZeroDivisionError:
    print("You cannot divide by zero!")#use when division might cause errors.


#ValueError:
try:
    num=int("abc")
except ValueError:
    print("invalid input!Please enter numbers only.")#Happens when converting wrong data types.


#FileNotFoundError:
try:
    f=open("data.txt","r")
except FileNotFoundError:
    print("File not found. Check the filename!")#useful when working with files.

#IndexError:
try:
    my_list=[1,2,3]
    print(my_list[5])
except IndexError:
    print("Index out of range!")#common in list/array operations.


#KeyError:
try:
    my_dict={"name":"Himaja"}
    print(my_dict["age"])
except KeyError:
    print("Key not found in dictionary!")#Happens when accessing missing dictionary keys.

#TypeError:
try:
    result="Hello"+5
except TypeError:
    print("Cannot add string and integer!")#occurs when mixing different data types

#AttributeError:
try:
    text="Python"
    print(text.reverse())
except AttributeError:
    print("String object has no method 'reverse'!")#Happens when you call a method that doesn't exist for that object

#ImportError:
try:
    import maths
except ImportError:
    print("Module not found.Did you mean 'math'?")
#Raised when a module or function can't be imported.


#NameError:
try:
    print(score)
except NameError:
    print("Variable not defined!")
#Raised when you use a variable that doesn't exist.'''

#IdentationError:
def greet():
    print("Hello,Python!")

