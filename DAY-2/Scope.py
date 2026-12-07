#scope 
#global variable
count=0
def fun():
  global count
  count=count+1
fun()
fun()
print(count)

#local variable
countt=0
# def add():
#   countt=countt+1                 it show error because countt is local variable and it is not defined in the function
# add()

#using the global keyword
score=0
def func():
  global score
  score+=1
  print(score)

func()
func()
print(score)

#nested function
def outer():
  x=10
  def inner():
    y=5
    print(x+y)
  inner()
outer()

def outer1():
  msg="it is outer function"
  def inner1():
    print(msg)
  inner1()
outer1()


#nonlocal keyword
def outer():
  c=0
  def inner():
    nonlocal c
    c+=1
    print("inner c:", c)
  inner()
  inner()
  print("outer c:", c)
outer()



#what is namespaces
# A namespace is a container that holds a collection of identifiers (variables, functions, classes) and their corresponding values. It provides a way to organize and manage these identifiers in a structured manner, preventing naming conflicts and ensuring that each identifier has a unique location in memory.

#types of namespaces
# 1. Built-in Namespace: Contains built-in functions and exceptions and .
# 2. Global Namespace: Contains identifiers defined at the top level of a module or script.
# 3. Local Namespace: Contains identifiers defined within a function or method. 
# 4. Enclosing Namespace: Contains identifiers defined in the enclosing function or method, if any.

a="global"
def outer():
  a="enclosing"
  def inner():
    a="local"
    print(a)
  inner()
  print(a)
outer()
print(a)
print(len("python"))


#common error and how to fix them
# 1. UnboundLocalError: This error occurs when you try to access a local variable before it has been assigned a value.
#    Fix: Use the global keyword to access the global variable or ensure the local variable is assigned a value before accessing it.

a=1
def f():
  global a
  a+=1
f()   

# 2. NameError: This error occurs when you try to access a variable that has not been defined.
#    Fix: Ensure the variable is defined before accessing it.

# def f():
#   y=5
# f()
# print(y)  # This will raise a NameError since 'y' is not defined in the global scope.

# 3. SyntaxError(nonlocal): This error occurs when the Python parser cannot understand the code.
#    Fix: Check the syntax of your code and correct any errors.
# def outer():
#   def inner():
#     nonlocal x  # This will raise a SyntaxError since 'x' is not defined in the enclosing scope.

# 4. syntaxError(global): This error occurs when the Python parser cannot understand the code.
#    Fix: Check the syntax of your code and correct any errors.
def f():
  print("Hello, World!")
#  print(x)  # This will raise a SyntaxError since 'x' is not defined in the global scope.
  #global x



#practice questions
#Q1 Easy
a=5
def f():
  a=10
  print(a)
f()
print(a)

#Q2-Medium
total=0
def add(n):
  global total
  total=total+n
add(5)
print(total)  # This will raise an UnboundLocalError since 'total' is referenced before assignment in the local scope of the function.

#Q3-Hard
def outer():
  x=1
  def inner():
    nonlocal x
    x+=5
  inner()
  inner()
  return x
print(outer())





  
   