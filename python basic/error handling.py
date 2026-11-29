# error handling
'''
try:
    a = int(input('a:'))
    b = int(input('b:'))
    print(a/b)
except ZeroDivisionError:
    print("canot divide by zero")
except ValueError:
    print("enter number only")
print("successfull")
'''
try:
    f = open("n.txt",'r')
    print(f.read())
    f.close()
except FileNotFoundError:
    f = open("n.txt",'w')
    f.write("file created")
    f.close()
