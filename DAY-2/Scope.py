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