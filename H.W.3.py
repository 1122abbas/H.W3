st = input("Enter your string: ")
count = 0
for ch in st.lower():
    if ch in "aeiou":
        count += 1
print(count)




numbers = [10, 25, 7, 99, 34]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("The largest number is:", largest)



for i in range(1,6):
 print("*"*i)



numbers = [1, 2, 2, 3, 4, 4, 5]

unique_list = []

for num in numbers:
 if num not in unique_list:
    unique_list.append(num)

    print("List without duplicates:", unique_list)





number = int(input("enter a number: "))

for n in range(1, 11):
    print(number, "x", n, "=", number * n)






    list1 = [1, 2, 3, 4]
    list2 = [3, 2, 5, 4]

    common = []

    for a, b in zip(list1, list2):
        if a == b:
            common.append(a)

    print("Common elements:", common)






    password = input("enter password: ")
    has_upper = False
    has_lower = False
    has_digit = False

    for ch in password:
        if ch.isupper():
            has_upper = True
        elif ch.islower():
            has_lower = True
        elif ch.isdigit():
            has_digit = True

    if len(password) >= 8 and has_upper and has_lower and has_digit:
        print("password is valid")
    else:
        print("password is not valid")




        def say_good_morning():
            print("Good Morning!")
        say_good_morning()


        def greet(name):
            print("Hello", name, "! Good Morning!")
        username = input("enter the name: ")
        greet(username)


        def sum_numbers(a, b):
            print("The sum is:", a + b)
        sum_numbers(5, 7)



def rectangle(length, width):
    area = length * width
    return area
length = float(input("Enter the length of the rectangle: "))
width = float(input("Enter the width of the rectangle: "))
print("The area of the rectangle is:", rectangle(length, width))




def largest_number(numbers):
    if numbers:
        largest = max(numbers)
        print("The largest number is:", largest)
    else:
        print("list is empty.")
n = int(input("enter the length of the list: "))
num_list = []
for i in range(n):
    num = int(input("enter the number: "))
    num_list.append(num)

largest_number(num_list)






def reverse(s):
    return s[::-1]

text = input("Enter a string: ")
print( reverse(text))






def factorial(n):
    if n < 0:
        return "not exist "
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

num = int(input("Enter a number: "))
print("The factorial is ", factorial(num))






def check(username, password):
    if not username or not password:
        return False
    if len(password) < 8:
        return False
    return True

user2 = input("Enter your username: ")
password2 = input("Enter your password: ")

if check(user2, password2):
    print("Credentials are valid")
else:
    print("Invalid username or password")




import random

def random_number():
    return random.randint(1, 100)

def guess(target):
    while True:
        guess = int(input("Guess the number (1-100): "))
        if guess < target:
            print("Too low!")
        elif guess > target:
            print("Too high!")
        else:
            print("good job  ")
            break

number_to_guess = random_number()
guess(number_to_guess)