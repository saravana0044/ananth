
'''
## Data structure

# list

ordered
allow duplicates
changeable
'''
'''
a = [1,2.3,4j,'hi',[2,3],'hi']
print(a)
print(type(a))

# index
print(a[0])
print(a[1:5])

a[0] = 50
print(a)

# methods
a = ['pen','note','paper']
print(a)

a.insert(1,'book')
print(a)

a.append('pencil')
print(a)

b = ('marker','eracer')
a.extend(b)
print(a)

a.remove('book')
print(a)

a.pop(2)
print(a)

a.pop()
print(a)

del a[0]
print(a)
'''

'''
a=[]
b=int(input("b:"))
a.append(b)
c=int(input("c:"))
a.append(c)
d=int(input("d:"))
a.append(d)
e=int(input("e:"))
a.append(e)

print(a)
'''
'''
a=[]
for i in range(10):
    b=input(f"value {i+1}: ")
    a.append(b)
print("numbers:",a)
'''

a=[]
vowels=["a","e","i","o","u"]
for i in range(5):
            b=input(f"name {i+1}: ")
            a.append(b)
print("names: ",a)

for s in "aeiou":
    for i in a:
        if i[0].lower()==s:
            print(i)




    
    
 











