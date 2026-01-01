name = input("Enter your name: ")
city = input("Enter your city: ")

print("Welcome " + name + " from " + city + "!")
num1= int(input("Enter first number: "))
num2= int(input("Enter second number: "))
if num1>num2:
    print(str(num1) + " is greater than " + str(num2))
else:
    print(str(num2) + " is greater than " + str(num1))
for i in range(1,10):
    if i%2==0:
        print(str(i))
def sum(a,b):
    print("The sum is: " + str(a+b))
sum(num1,num2)

print(len(name))
print(name.upper())
print(name.lower())
print(name.capitalize())


def add(a,b):
	sum = a+b
	print(str(sum))


add(5,6)
add(0.8,3.12)

number = int(input("Enter a number"))
count =0
for i in range(2,number):
	if (number%i ==0):
	    count+=1
if(count>1):
	print("The number is non prime")
else:
	print("The number is prime")




		
	





