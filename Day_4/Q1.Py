'''def even():
    for i in range(0,51):
        if i%2==0:
            print(i)
        else:
            i=i+1
even()
'''

'''
i=0
add=0
while i<=10:
    add+=i
    i+=1
print(add)

'''

'''
freq={}
word='mississippi'
def letter(word):
    for i in word:
        if i in freq:
            freq[i]+=1
        else:
            freq[i]=1
    print(freq)
letter(word)
    '''
 
'''
num=[1,2,3,4,5]
list=[]
def even(num):
    for i in range(1,len(num)):
        if i%2==0:
            list.append(i)
            i+=1
        else:
            i+=1
    print(list)
even(num)
'''
'''
a=int(input("Enter num1 : "))
b=int(input("Enter num2 : "))
def sum(a,b):
    res=a+b
    print("sum is :" ,res)
sum(a,b)
      '''

lst=[1,2,3,4,5]
#using another list
'''
reversed_list=[]
def reverse_list(lst):
    for i in lst:
        reversed_list.insert(0,i)
    print(reversed_list)
reverse_list(lst)
       '''
'''
#without using another list
start,end=0,4
while start<end:
    lst[start],lst[end]=lst[end],lst[start]
    start+=1
    end-=1
print(lst)

 '''
'''
import random
print(random.randint(1,100))
 '''
'''
for i in range(1, 51):
    if i % 2 != 0:  
        is_prime = True
        for j in range(2, int(i**0.5) + 1):
            if i % j == 0:
                is_prime = False
                break
        if is_prime and i != 1:
            print(i)
'''

#lst=["hi",22,23.5,[44.5,"hello",[2,4.5,"re",['e',24.5]]],44.5,48.5,"final"]
'''
print((len(lst)))
lst.reverse()
print(lst)
lst.reverse()
print(lst)
lst.append(56)
print(lst)
print(lst.pop())
print(lst)
lst.insert(5,"Apple")
print(lst)
lst[3][2][3].remove('e')
print(lst)
print(lst.count("hi"))
lst.clear()
print(lst)
lst.insert([5][1],"Apple")
print(lst)

'''
'''
example1 ={"A","B"}
example1.add("C")
print(example1)
'''
'''
#Create a set of numbers 1-20. Loop through and create a new set containing only numbers divisible by 3
set1={1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20}
res=set()
for i in set1:
    if i%3==0:
        res.add(i)
        i+=1
    else:
        i+=1
print(res)
   '''
lst=[1,2,3,4,5,[2,3]]
set1=set(lst)
print(set1)     