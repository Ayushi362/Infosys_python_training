#create a set
companies={'appl','bgb','dgth'}
print(companies)

list=[12,45,65,65,87,98,65]
#convert list to set
l1=set(list)
print(l1)


# create a blank set : check the type of the obj using type()
s={1,9,0}
print(s)
#s.clear()
print(type(s))

t=set()
print(t)
print(type(t))

#count no of element
print(len(s))

#find the max value
print(max(s))

#find the min value
print(min(s))

s.add(8)      # add the element in set
s.remove(9)  # it throw key error
s.discard(3) #  it does not throw error
s.pop()  # delete arbitary element from a set
del s
s1={1,2,3,4,5,6,7}
s2={2,3,45,6,7,77}
print(s1.union(s2))
print(s1.intersection(s2))