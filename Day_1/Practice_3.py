#create file
#f=open("filehandling.txt","x")
print("EMPLOYEE DETAILS ")
try:
 def write_employees():
    n = int(input("Enter number of employees: "))
    with open("employees.txt", "r") as f:
        for i in range(n):
            name = input("Enter employee name: ")
            phn_no = input("Enter Mobile no : ")
            line = name + "," + phn_no + "\n"
            f.write(line)
    print("Employee details saved.\n")

 def read_all():
    print("Reading all data using read():")
    with open("employees.txt", "r") as f:
        data = f.read()
        print(data)
 write_employees()
 read_all()
except Exception as e:
   print("File not found. ")