x={1,2,3,4,5,6}
print(x)
print(type(x))
print(len(x))
print(3 in x)
print(8 not in x)
for i in x:
    print(i)
x.add(20)
print(x)
y={7,8,9,10}
x.update(y)
print(x)
a={21,22,23,24,25}
b={21,27,28,23,30}
c=a.union(b)
print(c)
d=a.intersection(b)
print(d)
e=a.difference(b)
print(e)
f=a.symmetric_difference(b)
print(f)
x.remove(20)
print(x)
x.clear()
print(x)
del x