'''student = {"name": "Alice", "Age": 12 , "Grade":'A'}
print(student)

empty_dict ={} 
dict_constructor =dict(name="Bob", age=25)
dict_from_tuples =dict([("a",1),("b",2)])
'''
'''
book={"Title": "Python Mastery" , "Author" :"John Doe", "Year": 2023 , "Pages": 450 ,"Available" : True}
print(book)
print(f"The book '{book['Title']}' has {book['Pages']} Pages.")

'''

'''
student ={"name":"Alice","age":21,"grade":"A"}
name = student["name"]
print(name)
age = student.get("age")
print(age)
 '''

'''
product = {
    "id": 101,
    "name": "Laptop",
    "price": 999.99,
    "brand": "TechCorp"
}
ID=product["id"]
print(ID)
Name=product["name"]
print(Name)
Price=product["price"]
print(Price) 
Brand=product["brand"]
print(Brand)

category = product.get('name','Electronics')



print(f"Category: {category}")

# if 'warranty' in product:
#     print(f"Warranty: {product['warranty']}") 
# else:
#     print("Warranty information not available")
# print(product)
 '''

'''
employee = {
    "name": "Sarah Johnson",
    "employee_id": "E123",
    "salary": 50000,
    "department": "Sales"
}
 
# Tasks:
# 1. Increase salary by 10%
# 2. Change department to "Marketing"
# 3. Add performance rating of 4.5
employee["salary"] *= 1.10
employee["department"] = "Marketing"
employee["performance_rating"] = 4.5
print(employee)

'''
'''
car = {"brand": "Toyota", "model": "Camry"} 
# Method 1: Direct assignment
car["year"] = 2023
 # Method 2: Using update()
car.update({"color": "Blue", "price": 25000})
 # Method 3: Using setdefault()
car.setdefault("mileage", 0)  # Only adds if key doesn't exist
print(car)
'''
'''
cart={}
cart["Apple"] = {"quantity": 5, "price": 0.5}
cart["Banana"] = {"quantity": 3, "price": 0.3}
cart["Orange"] = {"quantity": 4, "price": 0.6}

total_cost=0
for item, details in cart.items(): 
    item_total = details["quantity"] * details["price"] 
    total_cost += item_total
    print(f"{item}: {details['quantity']} x ${details['price']} = ${item_total:.2f}")
print("Total_cost",total_cost)
cart.setdefault("Grape", {"quantity": 2, "price": 1.5})
print(f"Updated cart has {len(cart)} items")

'''

'''
#Remove Dictionary Items
student = {"name": "Alice", "age": 21, "grade": "A", "temp": "delete"}
 
#Method 1: 
#pop() - removes and returns value
grade = student.pop("grade")
print(student)
# Method 2: popitem() - removes last inserted pair
last_item = student.popitem()
print(student)
# Method 3: del - removes specific key

del student["name"]
print(student)
# Method 4: clear() - removes all items
student.clear()
 '''

'''
pythonuser_profile = {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "temp123",  # Should be removed
    "age": 28,
    "temp_token": "abc123",  # Should be removed
    "verified": True,
    "_debug": "test"  # Should be removed
}
del pythonuser_profile ["password"]
print(pythonuser_profile)
del pythonuser_profile ["temp_token"]
print(pythonuser_profile)

'''

pythonuser_profile = {
    "username": "john_doe",
    "email": "john@example.com",
    "password": "temp123",
    "age": 28,
    "temp_token": "abc123",
    "verified": True,
    "_debug": "test"
}
'''

for key in ["password", "temp_token"]:
    if key in pythonuser_profile:
        del pythonuser_profile[key]
for item, ch in list(pythonuser_profile.items()):
    if item[0] == "_":
        del pythonuser_profile[item]
print(pythonuser_profile)'''
