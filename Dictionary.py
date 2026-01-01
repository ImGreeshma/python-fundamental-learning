"""

students ={"Alice":"California", "Bob":"Texas", "Charlie":"New York"}
for student in students:
    print(student + " lives in " + students[student])

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")   
employees = {
"name":"Greeshma",
"emp_id":"1456620",
"email":"greeshma.b@abc.com",
"address":"chennai",
"salary":50000,
"role":"QA",
"experience":6
}
if "salary" in employees:
	print("salary exist")
else:
	print("salary not exist")
	
employees["experience"]="7"
employees["phone"]="9876543210"
print(employees)
for key,value in employees.items():
    print(str(key) + ": " + str(value))

#loop through keys
for key in employees:
   print(key)

#loop through values
for value in employees.values():
   print(value)

#loop through both keys and values
for key, value in employees.items():
   print(key, ":" ,value)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")   
employees =[ {
"name":"Malayalam",
"emp_id":"1456620",
"email":"greeshma.b@abc.com",
"address":"Chennai",
"salary":50000,
"role":"QA",
"experience":7
},
{
"name":"Lakshmi",
"emp_id":"1432388",
"email":"lakshmi.a@abc.com",
"address":"Madurai",
"salary":60000,
"role":"QA",
"experience":8
},
{
"name":"Madam",
"emp_id":"1434890",
"email":"gopika.g@abc.com",
"address":"Srivillipudur",
"salary":40000,
"role":"Frontend Developer",
"experience":4
},
{
"name":"Sai",
"emp_id":"1234567",
"email":"sai.m@abc.com",
"address":"Pondichery",
"salary":65000,
"role":"Java Developer",
"experience":5
}
]
for employee in employees :
	if (employee["experience"] >=5):
		print(employee["name"] + " has more than 5 years of experience")
		
for employee in employees:
	if (employee["name"].lower() == employee["name"][::-1].lower()):
		print(employee["name"] + " is a palindrome")
	else:
		print(employee["name"] + " is not a palindrome")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")  

employees = [
    {"name": "Anna", "exp": 5},
    {"name": "Bob", "exp": 2},
    {"name": "Cathy", "exp": 7}
]
index = 0
for i in range (1,len(employees)):
	print("running",i, "th time")
	if (employees[i]["exp"] > employees[index]["exp"]):
		index = i
print("Senior:", employees[index]["name"])

#alternative way
senior = employees[0]

for emp in employees:
    if emp["exp"] > senior["exp"]:
        senior = emp

print("Senior:", senior["name"])
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")  

response = {
    "status": 200,
    "message": "Success",
    "data": {
        "id": 101,
        "name": "Order1"
    }
}
key_matched =0
for key in response:
	if(key == "status" or key == "message" or key =="data"):
		key_matched +=1
if (key_matched != 3):
	print("Missing field")

#alternative way 
required_keys = ["status", "message", "data"]

for key in required_keys:
    if key not in response:
        print("Missing field")
        break
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

response = {
    "status": 200,
    "message": "Success",
    "data": {
        "id": 101,
        "name": "Order1"
    }
}
if "name" not in response["data"]:
    print("Order name missing")

#alternative way
if "data" in response:
    if "name" not in response["data"]:
        print("Order name missing")
else:
    print("Data section missing")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

#given 2 dictionaries
#keys might mismatch
#for same keys values might mismatch
expected = {"status": 200, "message": "Success"}
actual   = {"status": 500, "message": "Success"}
for key in expected:
	if(key not in actual):
		print("Key missing in actual:", key)
	else:
		if(expected[key]!=actual[key]):
			print("Mismatch in",key,": expected=",expected[key]," actual=",actual[key])
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# To count how many test cases passed and failed
results = {
    "TC01": "PASS",
    "TC02": "FAIL",
    "TC03": "FAIL",
    "TC04": "FAIL"
}

pass_count =0
fail_count= 0
for key in results:
	if(results[key] == "PASS"):
		pass_count+=1
	else:
		fail_count+=1
print(pass_count," test cases passed and", fail_count, " test cases failed")

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
#Print API names where response time > 150
apis = {
    "login": 120,
    "search": 180,
    "payment": 250,
    "logout": 90
}
for key in apis:
	if (apis[key] > 150):
		print(key)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# required field is the standard one
# response might missed required field
# response can have additional field
required_fields = ["status", "message", "data"]
response = {"status": 200, "message": "OK"}

for fields in required_fields:
	if fields not in response:
		print(fields)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Print order IDs where status is "FAILED"
# Print total amount of SUCCESS orders

response = {
    "status": 200,
    "orders": [
        {"id": 1, "amount": 500, "status": "SUCCESS"},
        {"id": 2, "amount": 1200, "status": "FAILED"},
        {"id": 3, "amount": 800, "status": "SUCCESS"}
    ]
}
total_amount=0
for key in response["orders"]:
	if (key["status"] == "FAILED"):
		print("Order ID with FAILED status:", key["id"])
	else:
		total_amount+=key["amount"]
print(total_amount)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Print first FAILED order ID and stop checking further
response = {
    "status": 200,
    "orders": [
        {"id": 1, "amount": 500, "status": "SUCCESS"},
        {"id": 2, "amount": 1200, "status": "FAILED"},
        {"id": 3, "amount": 800, "status": "SUCCESS"}
    ]
}
for key in response["orders"]:
	if (key["status"] == "FAILED"):
		print(key["id"])
		break
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Validate that each order contains all required fields
# Print order ID if any field is missing
required_order_fields = ["id", "amount", "status"]
response = {
    "status": 200,
    "orders": [
        {"id": 1, "amount": 500, "status": "SUCCESS"},
        {"id": 2, "amount": 1200, "status": "FAILED"},
        {"id": 3, "amount": 800, "status": "SUCCESS"}
    ]
}

for order in response["orders"]:
	for fields in required_order_fields:
		if(fields not in order):
			print("Order ID with missing field:", order["id"])
			break
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

llm_output = {
    "answer": "The capital of France is Paris",
    "confidence": 0.65,
    "sources": ["wiki", "britannica"]
}

if(llm_output["confidence"] <= 0.7 or len(llm_output["sources"]) == 0):
	print("Low confidence answer or missing sources")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

#Find the student who scored the highest marks
# Find the average marks
# Print students who scored above average

students = {
    "Anu": 78,
    "Ravi": 85,
    "Meena": 92,
    "Karthik": 67,
    "Divya": 88
}
highest_mark = 0
for mark in students:
	if(students[mark]> highest_mark):
		highest_mark = students[mark]
		highest_mark_holder = mark
average_marks = sum(students.values()) / len(students)
print(highest_mark_holder, " scored the highest marks")
print("Average marks:", average_marks)

for student in students:
	if(students[student] > average_marks):
		print(student)

#Check if a given phone number exists
#Update a contact’s number
# Add a new contact only if it doesn’t already exist
contacts = {
    "Amma": "9876543210",
    "Appa": "9123456789",
    "Akka": "9988776655"
}
contact_exist = True
for contact in contacts:
	if(contacts[contact] not in "8754725716"):
		contact_exist = False
if(contact_exist == False):
	print("Contact not Exist")
	contacts["Friend"] = "8754725716"
	print("Contact added successfully")
contacts["Bestie"] = "9876543210"
print(contacts)	


# Increase all product prices by 10%
# Store updated prices in the same dictionary
products = {
    "Laptop": 50000,
    "Phone": 25000,
    "Headphones": 2000
}
for product in products:
	products[product] = int(0.1*products[product]+ products[product])
print(products)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Find employees earning more than 50,000
# Find total salary expense
# Give 5% increment to employees earning less than 40,000
employees = {
    "E001": 45000,
    "E002": 60000,
    "E003": 38000,
    "E004": 72000
}
salary_expense=0
for employee in employees:
	salary_expense+=employees[employee]
	if (employees[employee] > 50000):
		print (employee, "earning more than 50000")
	elif(employees[employee] < 40000):
		employees[employee] = int(0.05*employees[employee]+employees[employee])
print("The salary expense is:", salary_expense)
print(employees)

# Recommended clear version
employees = {
    "E001": 45000,
    "E002": 60000,
    "E003": 38000,
    "E004": 72000
}

HIGH_SALARY = 50000
LOW_SALARY = 40000
INCREMENT = 0.05

# Print high earners & update low salaries
for emp, salary in employees.items():
    if salary > HIGH_SALARY:
        print(emp, "earning more than 50000")
    if salary < LOW_SALARY:
        employees[emp] = int(salary + salary * INCREMENT)

# Calculate expense AFTER increment
salary_expense = sum(employees.values())

print("The salary expense is:", salary_expense)
print(employees)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Count how many times each user logged in
# Find the most active user
# Output should be a dictionary like {"anu": 3, "ravi": 2, "meena": 1}
logins = ["anu", "ravi", "anu", "meena", "anu", "ravi"]
logins_count = {}
for user in logins:
	if (user in logins_count):
		logins_count[user]+=1
	else:
		logins_count[user] = 1
print(logins_count)
	
# Count how many orders are in each status
# Find all pending orders
orders = {
    "ORD001": "Delivered",
    "ORD002": "Pending",
    "ORD003": "Cancelled",
    "ORD004": "Pending"
}

for order in orders:
	if (orders[order] == "Pending"):
		print("Pending order:", order)

status = {}
for order in orders.values():
	if (order in status):
		status[order]+=1
	else:
		status[order] =1
print(status)
response = {
    "policy_id": "P123",
    "customer_name": "Ramesh",
    "premium": 12000
}

required_keys = ["policy_id", "customer_name", "premium", "start_date"]
# Reduce stock when an order is placed
# If stock < 5, mark it as Low Stock
inventory = {
    "Soap": 12,
    "Shampoo": 4,
    "Toothpaste": 20
}
user_order = input("What do you want to order today among Soap, Shampoo, Toothpaste?")
print("User ordered:", user_order)
for item in inventory:
	if(item.lower() == user_order.lower()):
		inventory[item]-=1
	if(inventory[item] < 5):
		print (item, "is Low Stock")
print(inventory)

# Check if all required keys exist
# Print missing fields
response = {
    "policy_id": "P123",
    "customer_name": "Ramesh",
    "premium": 12000
}

required_keys = ["policy_id", "customer_name", "premium", "start_date"]
for keys in required_keys:
	if(keys not in response):
		print("The key ", keys , "is missing in the response")
		
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Group employees by department
# Expected Output 
# {
#    "QA": ["Anu", "Meena"],
#    "Dev": ["Ravi", "Karthik"]
#}
employees = [
    {"name": "Anu", "dept": "QA"},
    {"name": "Ravi", "dept": "Dev"},
    {"name": "Meena", "dept": "QA"},
    {"name": "Karthik", "dept": "Dev"}
]


depart_group = {}
for employee in employees:
	if(employee["dept"] not in depart_group):
		depart_group[employee["dept"]] = []
	depart_group[employee["dept"]].append(employee["name"])
print(depart_group)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Find duplicate emails
# Print employees who share the same email
# {
#	"a@gmail.com" : ["E01","E03"],
#	"b@gmail.com" : ["E02"],
#	"c@gmail.com" : ["E03"]
#  }
employees = {
    "E01": "a@gmail.com",
    "E02": "b@gmail.com",
    "E03": "a@gmail.com",
    "E04": "c@gmail.com"
}

duplicate_emails = {}

for emp_id, email in employees.items():
    if email not in duplicate_emails:
        duplicate_emails[email] = []
    duplicate_emails[email].append(emp_id)

print(duplicate_emails)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Group students by grade. 
# Expected Output:{
#   "A": ["Anu", "Meena"],
#  "B": ["Ravi", "Divya"],
# "C": ["Karthik"]
#}

students = [
    {"name": "Anu", "grade": "A"},
    {"name": "Ravi", "grade": "B"},
    {"name": "Meena", "grade": "A"},
    {"name": "Karthik", "grade": "C"},
    {"name": "Divya", "grade": "B"}
]
grade_group = {}
for student in students:
	if(student["grade"] not in grade_group):
		grade_group[student["grade"]]=[]	
	grade_group[student["grade"]].append(student["name"])
print(grade_group)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~") 


# Group orders by status
orders = [
    {"order_id": "O1", "status": "Pending"},
    {"order_id": "O2", "status": "Delivered"},
    {"order_id": "O3", "status": "Pending"},
    {"order_id": "O4", "status": "Cancelled"},
    {"order_id": "O5", "status": "Delivered"}
]

order_group = {} 
for order in orders:
	if (order["status"] not in order_group):
		order_group[order["status"]]=[]	
	order_group[order["status"]].append(order["order_id"])

print(order_group)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
employees = {
    "E01": "QA",
    "E02": "Dev",
    "E03": "QA",
    "E04": "Dev",
    "E05": "HR"
}
role_group = {}
for id, role in employees.items():
	if(role not in role_group):
		role_group[role]=[]
	role_group[role].append(id)
print(role_group)


# Group by skill set
# Expected Output:
# {
#   "Python": ["Anu", "Ravi", "Meena"],
#   "SQL": ["Anu", "Divya"],
#   "Java": ["Ravi", "Karthik"],
#   "Testing": ["Meena", "Divya"]
# }
employees = [
    {"name": "Anu", "skills": ["Python", "SQL"]},
    {"name": "Ravi", "skills": ["Java", "Python"]},
    {"name": "Meena", "skills": ["Python", "Testing"]},
    {"name": "Karthik", "skills": ["Java"]},
    {"name": "Divya", "skills": ["Testing", "SQL"]}
]

skill_set = {}
for employee in employees:
	for skill in employee["skills"]:
		if(skill not in skill_set):
			
			skill_set[skill] = []
		skill_set[skill].append(employee["name"])
print(skill_set)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Count how many times each error occurs
# Print only errors that occurred more than 2 times
# {
#   "404": 4,
#   "500": 3
# }
logs = [
    "404", "500", "404", "403", "500",
    "404", "200", "500", "403", "404"
]

error_count = {}
for error in logs:
	if (error in error_count):
		error_count[error]+=1
	else:
		error_count[error]=1
filtered_errors= {}		
for key in error_count:
    if (error_count[key] > 2): 
        filtered_errors[key] = error_count[key]        
print(filtered_errors)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Find keys where value mismatch
# Find extra keys in actual response
expected_response = {
    "policy_id": "P123",
    "premium": 12000,
    "status": "Active"
}

actual_response = {
    "policy_id": "P123",
    "premium": 13000,
    "status": "Active",
    "currency": "INR"
}

for key in actual_response:
	if(key in expected_response):		
		if(actual_response[key] != expected_response[key]):
			print("Expected:", key, expected_response[key], "Actual:", key, actual_response[key])	
	else:
		print(key)
		
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Aggregation of expenses by category
# Expected Output:
# {
#   "Food": 430,
#   "Travel": 1500,
#   "Shopping": 2000
# }
expenses = [
    {"category": "Food", "amount": 250},
    {"category": "Travel", "amount": 1200},
    {"category": "Food", "amount": 180},
    {"category": "Shopping", "amount": 2000},
    {"category": "Travel", "amount": 300}
]
expense_aggregated ={}
for expense in expenses:
	if (expense["category"] in expense_aggregated):
		expense_aggregated[expense["category"]]+=expense["amount"]
	else:
		expense_aggregated[expense["category"]] = expense["amount"]
	
print(expense_aggregated)	
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Count how many students enrolled in each course
# Expected Output:
# {
#   "Python": 3,
#   "SQL": 2,
#   "Java": 1,
#   "Testing": 2
# }
enrollments = {
    "Anu": ["Python", "SQL"],
    "Ravi": ["Python", "Java"],
    "Meena": ["SQL", "Testing"],
    "Divya": ["Python", "Testing"]
}
student_by_course = {}
for course in enrollments.values():
	for c in course:
		if(c not in student_by_course):
			student_by_course[c]=1
		else:
			student_by_course[c]+=1 	
print(student_by_course)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# {
#   "Apple": 4,
#   "Banana": 3
# }
actions = [
    {"item": "Apple", "action": "add", "qty": 2},
    {"item": "Apple", "action": "add", "qty": 3},
    {"item": "Apple", "action": "remove", "qty": 1},
    {"item": "Banana", "action": "add", "qty": 5},
    {"item": "Banana", "action": "remove", "qty": 2}
]
my_stock = {}
for action in actions:
	if(action["item"] in my_stock):
		if(action["action"] == "add"):
			my_stock[action["item"]]+=action["qty"]
		else:
			my_stock[action["item"]]-=action["qty"]
	else:
		my_stock[action["item"]]=action["qty"]		
print(my_stock)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
"""
# Expected Output: ["Anu", "Meena"]
users = [
    {"name": "Anu", "active": True},
    {"name": "Ravi", "active": False},
    {"name": "Meena", "active": True},
    {"name": "Karthik", "active": False}
]
active_users = []
for user in users:
	if(user["active"] == True):
		active_users.append(user["name"])
print(active_users)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~") 
# {
#   "Anu": 3,
#   "Ravi": 1,
#   "Meena": 1
# }
orders = [
    {"customer": "Anu", "order_id": "O1"},
    {"customer": "Ravi", "order_id": "O2"},
    {"customer": "Anu", "order_id": "O3"},
    {"customer": "Meena", "order_id": "O4"},
    {"customer": "Anu", "order_id": "O5"}
]
ordered_customer = {}
for order in orders:
	if(order["order_id"] is not None):
		if(order["customer"] in ordered_customer):
			ordered_customer[order["customer"]]+=1
		else:
			ordered_customer[order["customer"]]=1
print(ordered_customer)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~") 

# Create a dictionary of products costing more than 50
# → name : price
products = [
    {"name": "Soap", "price": 40},
    {"name": "Shampoo", "price": 120},
    {"name": "Toothpaste", "price": 60},
    {"name": "Facewash", "price": 150}
]
product_by_price ={}
for product in products:
	if(product["price"] > 50):
		product_by_price[product["name"]] = product["price"]
print(product_by_price)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Group employees as:
# {
#   "Junior": ["Anu", "Meena", "Divya"],
#   "Senior": ["Ravi", "Karthik"]
# }
employees = [
    {"name": "Anu", "exp": 2},
    {"name": "Ravi", "exp": 5},
    {"name": "Meena", "exp": 3},
    {"name": "Karthik", "exp": 7},
    {"name": "Divya", "exp": 1}
]
employee_group = {}
employee_group["Junior"] = []
employee_group["Senior"] = []
for employee in employees:
	if(employee["exp"] >0 and employee["exp"] <4):
		employee_group["Junior"].append(employee["name"])
	else:
		employee_group["Senior"].append(employee["name"])
print(employee_group)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Aggregate total sales quantity for each product
# Expected Output:  
# {
#   "Pen": 17,  
#   "Pencil": 13,   
#   "Eraser": 3
# }
sales = [
    {"product": "Pen", "qty": 10},
    {"product": "Pencil", "qty": 5},
    {"product": "Pen", "qty": 7},
    {"product": "Eraser", "qty": 3},
    {"product": "Pencil", "qty": 8}
]

products_by_count = {}
for sale in sales:
	if(sale["product"] in products_by_count):
		products_by_count[sale["product"]]+=sale["qty"]
	else:
		products_by_count[sale["product"]]=sale["qty"]
print(products_by_count)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~") 
# Create a dictionary:
# {
#   200: [1, 4],
#   500: [2, 5],
#   404: [3]
# }
responses = [
    {"id": 1, "status": 200},
    {"id": 2, "status": 500},
    {"id": 3, "status": 404},
    {"id": 4, "status": 200},
    {"id": 5, "status": 500}
]
status_by_id ={}
for response in responses:
	if(response["status"] not in status_by_id):
		status_by_id[response["status"]]=[]
		status_by_id[response["status"]].append(response["id"])
	else:
		status_by_id[response["status"]].append(response["id"])
print(status_by_id)