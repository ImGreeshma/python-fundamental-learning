import requests
url = "https://jsonplaceholder.typicode.com/users/1"

response = requests.get(url)
my_response = response.json()
# print(response.text)
# print(response.json())
print(my_response["name"], my_response["email"])

num = 7
if num % 3 ==0:
    if num % 5 ==0:
        result = 'FizzBuzz'
    else:
        result = 'Fizz'
elif num % 5 ==0:
    result = 'Buzz'
else:
    result = (num)
print(result)