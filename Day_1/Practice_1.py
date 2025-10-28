n1=int(input("Enter a number1: "))
#print(type(n1))
n2=int(input("Enter number 2: "))
n3=int(input("Enter number3 : "))
print(max(n1,n2,n3))
#print("sum of the number is", n1 + n2)
if(n1>n2) and(n1>n3):
    print(n1,"is the greatest of all")
elif(n2>n3) and(n2>n1):
    print(n3, "is the greatest of all")
else:
    print(n2, "is the greatest of all" )