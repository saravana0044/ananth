'''
a=open("ak.txt","r")
print(a.read())
a.close()

print("-----------")

a=open("ak.txt","r")
print(a.readline())
a.close()

print("------------")

a=open("ak.txt","r")
print(a.readlines())
a.close()
'''
while True:
    
 a=input("Do u want new details(yes/no): ")

 if a.lower()=="yes":
   name=input("enter a name: ")
   age=input("enter a age: ")
   number=input("enter a number: ")
   district=input("enter a district: ")
   country=input("enter a country: ")

   a=open("ak.txt","w")
   a.write("name: "+ name +"\n")
   a.write("age: "+ age +"\n")
   a.write("number: "+ number +"\n")
   a.write("district: "+ district +"\n")
   a.write("country: "+ country +"\n")
   a.write("\n")
   a.close()    
   
   print("----\nNew student details\n----")
   a=open("ak.txt","r")
   print(a.read())
   a.close()
   
 elif a.lower()=="no":

   a=open("ak.txt","r")
   print(a.read())
   a.close()

   break
   
else:
    print("please enter yes or no")
a.close()

