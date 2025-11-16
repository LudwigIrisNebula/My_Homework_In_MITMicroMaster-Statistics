import numpy as np

def dot(x,y):
    return sum( a * b for a,b in zip(x,y))

def length(x):
    return sum(a*a for a in x) **0.5

x = [1,2,3]
y = [4,5,6]

list = (zip(x,y))
print(list)
for a,b in list:
    print(a,b)