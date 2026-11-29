
'''
for i in range(30):
     if i%2==0:
        print(i)
'''
'''
a=1
for i in range(1,11):
    a*=i
print(a)
'''
'''
for i in range(1,6):
    for a in range(1,i+1):
        print("*",end=' ')
    print()
'''
#ex
'''
a=int(input("count:"))
for i in range(a,-1,-1):
              print(" "*i,'*'*(a-(i-1)))
'''
'''
def
        if i%2==1:
            print(i)

lp(10)
'''
'''
def a(i):
    for a in range(1,i+1):
        print(" ",end='*')
a(6)
'''

'''
def check(name,age):
   if age>=18:
     print(f"{name} is eligible for vote")
   else:
     print(f"{name} is not eligible for vote")


check("anandh",20)
check("arun",10)
check("bala",30)
check("charu",25)
    
'''
'''

def check(name,tam,eng,maths,science,social):
   total=tam+eng+maths+science+social
   if tam<35 or eng<35 or maths<35 or science<35 or social<35:
     print('fail')
   elif total>400:
     print(f"{name}  is A grade")
   elif total>300:
     print(f"{name}  is B grade")
   elif total>200:
     print(f"{name}  is C grade")
   elif total>150:
     print(f"{name}  is D grade")
   else:
    print(f"{name}  is a fail")
    
check("ananth",60,89,75,30,50)
check("saravana",60,70,90,76,98)
check("arun",78,95,96,86,68)
check("santhosh",89,78,98,46,57)
'''

def check(year):
     if year%4==0:
        return "leap year"
     else:
        return "non leap year"

print(check(2026))
print(check(2024))

def s():
   print('hello')

s()
s()
s()
s()

def a():
        print('hi')

a()
a()
a()
a()

s()

def name():
        return"anantha"
print(name())

b=name()
print(b+" kumar")

c=a()
print(c)

'''
'''
def a():
  print("even")
a()   

'''
''''
def check(x):
     if x%2==0:
        return "Even"
     else:
        return "Odd"
print(check(4))
print(check(5))
'''
'''
def ab(a): # perameter
    return a*2

print(ab(50)) # argument
print(ab(20))
print('--------------')

def mu(a,b,c):
    return a+b-c

print(mu(5,6,1))
print('-------------')
def lp(a):
    for i in range(a):
