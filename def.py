#def display():
#    print("the girl is beautiful")

#display()



#def product(x,y):
 #   print(x*y)
#x=int(input("enter value of x"))
#y=int(input("enter value of y"))
#product(x,y)


##def even(limit):
    #for i in range(1,limit+1):
        #if i %2==0:
           # print (i)
#a=int(input("enter limit"))
#even (a)


#def even(limit):
 #   for i in range(1,limit+1):
 #       if i%2==0:
#print(i)
#a=int(input("enter a limit"))
#even(a)

# def add(limit):
#     sum=0
#     for i in range(n+1):
#         sum=sum+i
#     print(sum)
# n=int(input("enter a number:"))
# add(n)

# def product(limit):
#     fact=1
#     for i in range (1,n+1):
#         fact=fact*i
#     print(fact)
# n=int(input("enter a number:"))
# product(n)


# def even(n,m):
#     sum=0
#     for i in range(n,m+1):
#         if i%2==0:
#             sum=sum+i
#     print(sum)
# n=int (input("enter lower limit:"))
# m=int(input("enter upper limit:"))
# even(n,m)




def multiply(n):
    product=1
    for i in range(1,11):
        product=i*n
        print(i,"*",n,"=",product)
n=int(input("enter a number:"))
multiply(n)