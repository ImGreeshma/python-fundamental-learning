"""
my_tuple = (1, 2, 3)
for item in my_tuple:
    print(item)

t = (5, -2, 10, -8, 3)
total_negative = 0
for num in t:
    if num > 0:
        print(num)
    else:
        total_negative +=1
print("Total negative numbers:", total_negative)

t = 5,2,10,-8,3
a,b,*rest = t
print(a)
print(b)
print(t)
print(rest)

# Print:
# 1. First element
# 2. Last element
t = (10, 20, 30, 40, 50)
print(t[0])        # Output: 10
print(t[-1])

# 1. Count how many times "apple" appears
# 2. Print index of "banana"
t = ("apple", "banana", "apple", "cherry")
print(t.count("apple"))
print(t.index("banana"))

# Print only positive numbers
t = (3, -1, 4, -5, 0)
for num in t:
    if num > 0:
        print(num)

# Unpack values and print their sum
t = (100, 200, 300)
a, b, c = t
print(a + b + c)

# Swap values without using a temporary variable
a = 5
b = 10
a, b = b, a
print(a)
print(b)

# Find the maximum positive number
# (Ignore negative values)
t = (5, -3, 12, -7, 9)
max_positive = None
for num in t:
    if num > 0:
        if max_positive is None or num > max_positive:
            max_positive = num
print("Maximum positive number:", max_positive)

#alternative approach
t = (5, -3, 12, -7, 9)
positive_numbers = [num for num in t if num > 0]
if positive_numbers:
    print("Maximum positive number:", max(positive_numbers))
else:
    print("No positive numbers found.")

# Unpack the response
# Print only the message if status is 200
def get_api_response():
    return 200, "Success", True
status_code, message, status = get_api_response()
if(status_code ==200):
	print (message)

# Print policy IDs where status code is >= 200 and < 300
t = (
    ("POL001", 200),
    ("POL002", 404),
    ("POL003", 201)
)
for policy_id, status_code in t:
    if 200 <= status_code < 300:
        print(policy_id)

# Convert this tuple into a dictionary
t = (
    ("name", "Greeshma"),
    ("role", "QA Analyst"),
    ("experience", 6)
)
employee = {}
for key, value in t:
	employee[key] = value
print(employee)

# alternative approach
employee = dict(t)
print(employee)

# 1. Try to change the list inside the tuple
# 2. Explain why it works or fails
t = (1, [2, 3], 4)
t[1][0] = 8
print(t)

request = ("GET", "/policies", 200)
cache = {}
cache[request] = "Success"
print(cache)


# Safely extract:
# policy_id
# status_code
# message (optional, default = "NA")
records = [
    ("POL001", 200,),
    ("POL002", 404, "Not Found", "2.350 ms"),
    ("POL003", 201,)
]
for policy_id, status_code, *rest in records:
	message = rest[0] if rest else "NA"
	responsetime = rest[1] if rest else "NA"
	print(policy_id,status_code,message, responsetime)

# Sort responses by status code	
responses = [
    (200, "OK"),
    (500, "Internal Server Error"),
    (404, "Not Found"),
    (400, "Bad Request"),
    (201, "Created"),
    (401, "Unauthorized")
]
sorted_response = sorted(responses)
print(sorted_response)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Demonstrate immutability of tuples
t = (1, 2, 3)
old_t = t        # save reference

print(id(t))     # old memory
print(id(old_t)) # same memory

t += (4, 5)

print(id(t))     # new memory
print(id(old_t)) # still old memory

print(t)
print(old_t)

# Use a tuple as a dictionary key (dictionary keys must be immutable)
d = {}
dic ={}
d[(1, 2)] = "ok"      # tuple as key
dic[([1, 2])] = "fail" # list as key (will raise an error)
print(d)
print(dic)
"""
print((1, 10) > (2, 0))
print((1,5,3) < (1,5,4))
print((1,2)>(1,2,0))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Compare tuples using lambda function

tuples = [(1, 2), (3, 4), (1, 1)]
sorted_tuples_using_first_element = sorted(tuples, key=lambda x: x[0])
sorted_tuples_using_second_element = sorted(tuples, key=lambda x: x[1])

print(sorted_tuples_using_first_element)
print(sorted_tuples_using_second_element)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
def f():
    return 1,  # return 1 --> type: int

print(type(f()))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Unpack the tuple
# Validate:
# Status code is 200
# Policy status is "ACTIVE"
# Print “Policy valid” only if both are true
def get_policy():
    return "POL1001", 200, "ACTIVE"

policy_number, status_code, status = get_policy()
if (status_code == 200 and status == "ACTIVE"):
	print ("Policy valid")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Print only the API names whose status codes indicate success (200–299).
test_cases = (
    ("Login API", 200),
    ("Create Policy API", 201),
    ("Delete Policy API", 204),
    ("Invalid API", 404)
)
for api_name, status_code in test_cases:
    if 200 <= status_code < 300:
        print(api_name)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

api_response = ("POL5001", "ACTIVE", 2500)
db_response  = ("POL5002", "ACTIVE", 2500)
if(api_response == db_response):
	print("Data matched")
else:
	print("Mismatch found")
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")