"""
def multiply(x, y):
    return x * y

print(multiply(3, 4))
print(multiply(5, 6))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
def api_request(endpoint, *params, **headers):
    print("Endpoint:", endpoint)
    print("Params count:", len(params))
    print("Auth:", headers.get("Authorization", "No Auth"))

api_request(
    "/login",
    "username=admin",
    "password=1234",
    Authorization="Bearer token123"
)

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function is_even_or_odd that:
# Takes a number as input
# Returns "Even" if the number is even, "Odd" if odd
def is_even_or_odd(number):
	if(number%2==0):
		return "Even"
	else:
		return "Odd"
print(is_even_or_odd(10))  
print(is_even_or_odd(7))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function sum_of_list that:
# Takes a list of numbers
# Returns the sum of all numbers
def sum_of_list(numbers):
	total = 0
	for num in numbers:
		total += num
	return total

print(sum_of_list([1, 2, 3, 4]))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function min_max that:
# Takes a list of numbers
# Returns minimum and maximum values
def min_max(numbers):
	minimum = min(numbers)
	maximum = max(numbers)
	return minimum, maximum
minimum, maximum = min_max([4, 8, 1, 9])
print(minimum)  
print(maximum)
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function get_employee_role that:
# Takes a dictionary employee with keys "name" and "role"
# Returns the role
def get_employee_role(employee):
	return employee["role"]

emp = {"name": "Greeshma", "role": "QA"}
print(get_employee_role(emp))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function filter_even_numbers that:
# Takes a list of numbers
# Returns a new list containing only even numbers
def filter_even_numbers(numbers):
	even_numbers =[]
	for num in numbers:
		if (num%2==0):
			even_numbers.append(num)
	return even_numbers
print(filter_even_numbers([1, 2, 3, 4, 5, 6]))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function validate_login that:
# Takes username and password
# If username is "admin" AND password is "1234"
# return "Login Successful"
# Else
# return "Invalid Credentials"
def validate_login(username, password):
	if(username == "admin" and password == "1234"):
		return "Login Successful"
	else:
		return "Invalid Credentials"
print(validate_login("admin", "1234"))
print(validate_login("admin", "wrong"))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function check_test_status that:
# Takes a status string ("Pass" or "Fail")
# Returns:
# "Test passed successfully" if status is "Pass"
# "Test failed" if status is "Fail"
# "Invalid status" for anything else
def check_test_status(status):
	if(status == "Pass"):
		return "Test passed successfully"
	elif(status == "Fail"):
		return "Test failed"
	else:
		return "Invalid status"

print(check_test_status("Pass"))
print(check_test_status("Fail"))
print(check_test_status("Blocked"))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function validate_response that:
# Takes status_code
# Returns:
# "Success" if status code is 200
# "Client Error" if status code is 400
# "Server Error" if status code is 500
# "Unknown Status" otherwise
def validate_response(status_code):
    if(status_code == 200):
        return "Success"
    elif(status_code == 400):
        return "Client Error"
    elif(status_code == 500):
        return "Server Error"
    else:
        return "Unknown Status"
print(validate_response(200))
print(validate_response(400))
print(validate_response(500))
print(validate_response(302))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function execution_summary that:
# Takes a list of test results like: ["Pass", "Fail", "Pass", "Pass"]
# Returns count of passed tests
def execution_summary(results):
	pass_count=0
	for result in results:
		if(result == "Pass"):
			pass_count+=1
	return pass_count
print(execution_summary(["Pass", "Fail", "Pass", "Pass"]))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function get_api_message that:
# Takes a dictionary response
# Returns value of "message"
# If "message" key is missing → return "No message found"

def get_api_message(response):
	if "message" in response:
		return response["message"]
	else:
		return "No message found"

print(get_api_message({"message": "Login success"}))
print(get_api_message({"status": 200}))

# Write a function count_items that:
# Takes a list
# Returns how many items are in the list
def count_items(items):
	return len(items)
print(count_items(["apple", "banana", "orange"]))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function longest_word that:
# Takes a list of words
# Returns the longest word
def longest_word(words):
	longest = len(words[0])
	longest_word_is = words[0]
	for i in range(1,len(words)):
		if (longest < len(words[i])):
			longest = len(words[i])
			longest_word_is = words[i]
		
	return longest_word_is
print(longest_word(["Developer Community","QA", "Automation", "API", "Testing"]))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function is_user_active that:
# Takes a dictionary like:
# {"name": "Greeshma", "active": True}
# Returns "Active" if active is True
# Else returns "Inactive"

def is_user_active(user):
	if(user["active"] == True):
		return "Active"
	else:
		return "Inactive"
print(is_user_active({"name": "Greeshma", "active": True}))
print(is_user_active({"name": "Anu", "active": False}))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function list_to_dict that:
# Takes two lists:
# keys = ["name", "role", "experience"]
# values = ["Greeshma", "QA", 6]
# Returns a dictionary

def list_to_dict(keys, values):
	my_dict = {}
	for i in range (len(keys)):
		my_dict[keys[i]] = values[i]
	return my_dict

print(list_to_dict(
    ["name", "role", "experience"],
    ["Greeshma", "QA", 6]
))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function get_user_email that:
# Takes a dictionary user
# Returns the email if exists, else "Email not found"

def get_user_email(user):
   email = user.get("email", "Email not found")
   return email
print(get_user_email({"name": "Greeshma", "email": "greeshma@test.com"}))
print(get_user_email({"name": "Anu"}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function is_user_active that:
# Takes a dictionary like:
# {"name": "Greeshma", "active": True}
# Returns "Active" if active is True
# Else returns "Inactive"
# use get() method of dictionary
def is_user_active (employee):
	return "Active" if employee.get("active") else "Inactive"
print(is_user_active({"name": "Greeshma", "active": True}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function filter_fibonacci that:
# Takes a list of numbers
# Returns a list of numbers that are Fibonacci numbers
# Hint: Fibonacci sequence: 0, 1, 1, 2, 3, 5, 8, 13, …

def filter_fibonacci(numbers):
	limit = max(numbers)
	first = 0
	second = 1
	Fibonacci = [first,second]
	return_list = []
	while True:
		next=first+second
		first = second
		second=next
		Fibonacci.append(next)			
		if next > limit:
			break	
	for num in numbers:
		if num in Fibonacci:
			return_list.append(num)
	return return_list	
		
print(filter_fibonacci([1, 4, 5, 6, 8, 10, 13]))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write a function palindrome_words that:
# Takes a dictionary {word: frequency}
# Returns a list of words that are palindromes
# Hint: A palindrome reads the same forwards and backwards

def palindrome_words(words_dict):
	palindrome =[]
	for word in words_dict:
		if(word.lower() == word[::-1].lower()):
			palindrome.append(word)
	return palindrome
print(palindrome_words({"madam": 3, "test": 5, "level": 2}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function validate_llm_response that:
# Takes a dictionary like:
# {
#   "answer": "Paris",
#   "confidence": 0.92
# }
# Rules:
# If "answer" key missing → "Invalid response"
# If confidence < 0.7 → "Low confidence"
# Else → "Accepted"

def validate_llm_response(llm_response):
	if "answer" not in llm_response:
		return "Invalid response"
	if "confidence" in llm_response and llm_response["confidence"] < 0.7:
		return "Low confidence"
	return "Accepted"
print(validate_llm_response({"answer": "Paris", "confidence": 0.92}))
print(validate_llm_response({"answer": "Paris", "confidence": 0.4}))
print(validate_llm_response({"confidence": 0.9}))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function detect_hallucination that:
# Takes:
# answer (string)
# sources (list)
# If answer exists but sources list is empty → "Possible hallucination"
# Else → "Valid answer"

def detect_hallucination(answer,source):
	if(len(source)==0):
		return "Possible hallucination"
	else:
		return "Valid answer"
print(detect_hallucination("Paris is capital", []))
print(detect_hallucination("Paris is capital", ["wiki"]))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Write a function count_failed_responses that:
# Takes a list of API responses:
# [
#   {"status": 200},
#   {"status": 500},
#   {"status": 400},
#   {"status": 200}
# ]
# Count how many responses are not 200
def count_failed_responses(response):
	total=0
	for status in response:
		if (status["status"] !=200):
			total+=1
	return total
print(count_failed_responses([
  {"status": 200},
  {"status": 500},
  {"status": 400},
  {"status": 200}
]))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# An LLM API returns this response:
# response = {
#     "result": {
#         "answer": "Paris",
#         "confidence": 0.85
#     }
# }
# Task
# Write a function validate_nested_llm_response that:
# If "result" key is missing → "Invalid response"
# If "answer" missing inside result → "Invalid response"
# If confidence < 0.7 → "Low confidence"
# Else → "Accepted"
def validate_nested_llm_response (response):
	if "result" not in response or "answer" not in response["result"]:
		return "Invalid response"
	if response["result"]["confidence"] <0.7:
		return "Low confidence"
	return "Accepted"	
print(validate_nested_llm_response({
    "result": {"answer": "Paris", "confidence": 0.85}
}))
print(validate_nested_llm_response({
    "result": {"answer": "Paris", "confidence": 0.4}
}))

print(validate_nested_llm_response({}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

# Batch inference response:
# responses = [
#     {"answer": "Paris", "confidence": 0.9},
#     {"answer": "London", "confidence": 0.5},
#     {"answer": "Berlin", "confidence": 0.8}
# ]
# Task
# Write a function count_low_confidence_answers that:
# Counts how many answers have confidence < 0.7
# Return the count

def count_low_confidence_answers (llm_response):
	total=0
	for response in llm_response:
		if(response["confidence"] <0.7):
			total+=1
	return total
print(count_low_confidence_answers([
    {"answer": "Paris", "confidence": 0.9},
    {"answer": "London", "confidence": 0.5},
    {"answer": "Berlin", "confidence": 0.8}
]))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")	
def count_failed_predictions(responses):
	total=0
	for response in responses["predictions"]:
		if(response["confidence"] <0.7):
			total+=1
	return total
print(count_failed_predictions({
    "predictions": [
        {"label": "spam", "confidence": 0.8},
        {"label": "ham", "confidence": 0.4},
        {"label": "spam", "confidence": 0.9}
    ]
}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
"""
# Mixed Valid / Invalid LLM responses
# responses = [
#     {"answer": "Paris", "confidence": 0.9},
#     {"answer": "London"},
#     {"confidence": 0.8},
#     {"answer": "Berlin", "confidence": 0.4}
# ]
# Task
# Write a function count_invalid_responses(responses) that:
# Counts responses where
# "answer" key is missing OR
# "confidence" key is missing OR
# confidence < 0.7
def count_invalid_responses(responses):
	total =0
	for response in responses:
		if ("answer" not in response or "confidence" not in response or response["confidence"] < 0.7):
			total+=1
	return total	
print(count_invalid_responses([
    {"answer": "Paris", "confidence": 0.9},
    {"answer": "London"},
    {"confidence": 0.8},
    {"answer": "Berlin", "confidence": 0.4}
]))


# Write count_failed_api_calls(api_response) that:
# Loops through "data"
# Counts entries where:
# "status" is missing OR
# status is not 200
def count_failed_api_calls(api_response):
	total =0
	for key in api_response["data"]:
		if("status" not in key or key["status"] !=200):
			total+=1
	return total
print(count_failed_api_calls({
    "data": [
        {"id": 1, "status": 200},
        {"id": 2, "status": 500},
        {"id": 3},
        {"id": 4, "status": 400}
    ]
}))

print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")	
# Write get_accepted_answers(llm_output) that:
# Returns a list of texts
# Accept only if:
# "text" exists
# "confidence" exists
# confidence ≥ 0.7

def get_accepted_answers(llm_output):
	text = []
	for output in llm_output["predictions"]:
		if("text" in output and "confidence" in output and output["confidence"] >=0.7):
			text.append(output["text"])
	return text
print(get_accepted_answers({
    "predictions": [
        {"text": "Answer A", "confidence": 0.8},
        {"text": "Answer B", "confidence": 0.6},
        {"text": "Answer C"},
        {"confidence": 0.9}
    ]
}))
print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
# Write count_low_confidence_outputs(response) that:
# Navigates through:
# results → outputs
# Counts answers where confidence < 0.7

def count_low_confidence_outputs(response):
	total=0
	for result in response["results"]:
		for output in result["outputs"]:
			if(output["confidence"] < 0.7):
				total+=1	
	return total		
print(count_low_confidence_outputs({
    "results": [
        {
            "model": "gpt",
            "outputs": [
                {"answer": "Paris", "confidence": 0.9},
                {"answer": "Rome", "confidence": 0.4}
            ]
        },
        {
            "model": "bert",
            "outputs": [
                {"answer": "Berlin", "confidence": 0.8}
            ]
        }
    ]
}))