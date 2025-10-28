# swapping numbers
#Exception handling

a=int(input("Enter number 1: "))
b=int(input("Enter number 2: "))
try:
    print(a/b)
except ZeroDivisionError :
    print("division by zero exception")
finally:
    print("Division is done")

 