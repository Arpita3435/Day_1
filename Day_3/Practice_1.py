'''def num():
     for i in range(1,12):
          print(i)
num()'''

#sum of n natural numbers
'''
n=int(input("Enter the number: "))
ans=0
for i in range(1,n+1):
     ans+=i
     i=i+1
print(ans)
'''

#pattern 
''' *
    * *
    * * *
    * * * * '''
'''
n=int(input("Enter the number : "))
for i in range(0,n+1):
     for j in range(1,i+1):
       print("*", end=" ")
     print()

    '''

#Enumerate for printing Index
'''
colors = ["red", "blue", "green", "yellow"]

for i,color in enumerate(colors):
    print(f"{i} : {color}")'''
#starting index is given
'''
for index, x in enumerate(colors, start=1):
    print(index, x)'''

#list to set

'''
unique=["apple","mango","papaya","apple"]
result=set(unique)
print(result)'''
'''
numbers=set([1,2,3,4,5,5])
print(numbers)
answer=set(["jay",tuple({1,2,3,4,2,2}),tuple([1,2,3]),4,5])
print(answer)'''
'''
sales=[20,30,40,100,200,300,55]

for i in range(len(sales)):
    if sales[i] > 100 or sales[i]==100:
        print(sales[i]) '''

#list comprehension
'''
order_greater=[sale for sale in sales if sale >= 100]
print(order_greater)

'''

'''
num=[2,67,90,45,24,78,100]
even_no=[i for i in num if i%2==0]
odd_no=[i for i in num if i%2!=0]
print(even_no)
print(odd_no)
'''

#LOGGER
#import logging
'''
n=int(input("Enter the number of elments : "))
list=[]
for i in range (n):
    elements=input("Enter the items: ")
    list.append(elements)
print(list)
    '''

#STRINGS
#immutable
'''
var1 = 'Hello   World!'
var2 = "Python Programming"
print ("var1[0]: ", var1[0])
print ("var2[1:5]: ", var2[1:5]) # VAR2[START:END]'''

var1 = 'Hello World!'
'''
print ("Updated String :- ", var1[:6] + 'Python')
print(var1.upper()) # convert to upper case
print(var1.strip()) #removes any whitespace from the beginning or the end:
print(var1.replace("H", "J"))#replaces a string with another string
print(var1.split('o')) #splits the string into substrings if it finds instances of the separator
print(var1[-1:]) #-1 is lst character
print(var1[::-1]) #reverse string
'''
'''

for char in var1:
     print(char)
'''

#frequency of char
'''
freq={}
for char in var1:
    if char in freq:
        freq[char]+=1
    else:
        freq[char]=1
print(freq)'''

#string concatination
''''
#This is for +operator
str1="Hello"
str2="World"
print ("String 1:",str1)
print ("String 2:",str2)
str3=str1+" "+str2
print("String 3:",str3)
 
#This is for * operator
newString = "Hello" * 3
print(newString)
 
#String Concatenation with both '+' and '*' operators
 
str1="Hello"
str2="World"
print ("String 1:",str1)
print ("String 2:",str2)
str3=str1+str2*3
print("String 3:",str3)
str4=(str1+str2)*3
print ("String 4:", str4)
 
#Concatenating string with space
 
str1="Hello"
str2="World"
blank=" "
print ("String 1:",str1)
print ("String 2:",str2)
str3=str1+blank+str2
print("String 3:",str3)
 '''
'''
#FORMAT() METHOD
item1 = int(input("Enter price1 : "))
item2 = int(input("Enter price2 : "))
total = f'Total: {item1 + item2}'
print(total)
'''
'''
vowels=['a','e','i','o','u']
count=0
strings=input("Enter the string: ")
lower=strings.lower()
for char in lower:
    if char in vowels:
        count+=1
    else:
        count=1
print("The number of vowels is",count)
        '''