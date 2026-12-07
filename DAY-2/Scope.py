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