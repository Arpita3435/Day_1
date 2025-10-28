'''Tuples=("hello",1,23,("hi",'a',24.5,('re',22,22.5)),45,44)
print(len(Tuples))
print(Tuples[3][3][0])

'''
creds={'ram':'1234','krish':'3241','pavan':'1432'}
username=input("Enter the username :")
password=input("Enter the password : ")
for username in creds:
    if creds[username] =='ram':
        creds[username][password]== '1234'
        print("welcome")
    else:
        print("Invalid Input")
        

        '''
if username in creds and creds[username] == password : 
    print("WELCOME")
else:
    print("Invalid Input")'''




