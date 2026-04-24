# #f=open("handling.txt","x")
# f=open("handling.txt","w")
# f.write("My name is Mirsha \n")
# f.write("I am a beautiful girl \n")
# f.close()
# f=open("handling.txt","a")
# f.write("Now i doing an intership in python ")
# f.close()
# f=open("handling.txt","r")
# #x=f.read(5)
# #print(x)
# x=f.readline()
# print(x)
# y=f.readline()
# print(y)
# f.close()
#f=open("mr.txt","x")
#f.close()
#import os
#os.remove("mr.txt")





f=open("anu.txt","w")
f.write("I am Anaswara P \n")
f.close()
f=open ("anu.txt","r")
x=f.read()
f.close()

#f=open("mirsha.txt","x")
f=open("mirsha.txt","w")
f.write(x)
f.close()
f=open("mirsha.txt","a")
f.write("hellooo")
f.close()
f=open("mirsha.txt","r")
z=f.read()
f.close()
f=open("anu.txt","w")
f.write(z)




