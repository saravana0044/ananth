#print("hello\nwelcome")
name="ananth"
age=20
'''
print(f"my name is {name} and age is {age}")
print("c:\\users\\")
print("it\'s welcome")
print('it\"s welcome')
print("hello\rwelcome")

list=[1,2,3,4]
print(type(list))
print(list)
tuple=(1,2,3,4)
print(type(tuple))
print(tuple)
set={1,2,3}
print(type(set))
print(set)
dict={"apple":2,"banana":4}
print(type(dict))
print(dict)
'''
'''
a="12"
print(type(a))
b=int(a)
print(type(b))
'''

s="learn python"
s1="programming"
print(s.startswith("i"))
print(s.endswith("g"))
print(len(s))
print(s+s1)
print(s*3)
print(s.replace("python","java"))

print(s.find("py"))
#strip,lstrip,rstrip  ->remove white spaces

a="###hello###"
print(a.strip())
print(a.lstrip("#"))
print(a.rstrip("#"))
#title  ->first character capital
print(a.title())
print(a.upper())
print(a.lower())
print(s1.swapcase())

#slice(start,end-1,step) access [:]

print(s[0:6:2])
print(s[0:])
print(s[:7])

print(s[::-1])
print(s[-1:-6])

b="abc1234"
print(b.isdigit())
print(b.isalpha())
print(b.isalnum())

print(b.islower())
print(b.isupper())

text="hello"
print(text.count('e'))


a="apple,banana,orange"
a1=a.split(",")

text="-".join(a1)
print(text)



