## file handling
'''
a = open(file name,mode)
'''
# modes
'''
x - create a file
w - create and write a file
a - write from last line
r - read a file
'''

# create
'''
a = open("sample.txt","x")
print("file created")
'''

# write
'''
a = open("sample.txt","w")
a.write("programming")
a.close()
'''

# append
a = open("sample.txt",'a')
a.write(" python\n")
a.close()

# read
'''
read()
readline()
readlines()
'''

print("----read----")
f = open("sample.txt",'r')
print(f.read())
f.close()

print("----readline----")
f = open("sample.txt",'r')
print(f.readline())
print(f.readline())
f.close()

print("----readlines----")
f = open("sample.txt",'r')
