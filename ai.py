def square(n):
    return n * n

def cube(n):
    return n * n * n'''
    
'''import operations

n = int(input("Enter number: "))
print("Square:", operations.square(n))
print("Cube:", operations.cube(n))'''

'''import random

number = random.randint(1, 100)

while True:
    guess = int(input("Guess number (1-100): "))

    if guess == number:
        print("Correct!")
        break
    elif guess < number:
        print("Too low!")
    else:
        print("Too high!")'''
'''import math

n = int(input("Enter number: "))

print("Square root:", math.sqrt(n))
print("Power (n^2):", math.pow(n, 2))
print("Factorial:", math.factorial(n))'''  
def check_even_odd(n):
    if n % 2 == 0:
        return "Even"
    else:
        return "Odd"

print(check_even_odd(int(input("Enter number: "))))'''

'''def factorial(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

print(factorial(int(input("Enter number: "))))'''


'''def largest(a, b, c):
    return max(a, b, c)

a = int(input())
b = int(input())
c = int(input())

print("Largest:", largest(a, b, c))'''


'''def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for ch in s:
        if ch in vowels:
            count += 1
    return count

print("Vowel count:", count_vowels(input("Enter string: ")))'''


'''while True:
    a = float(input("Enter first number: "))
    op = input("Enter operator (+ - * /): ")
    b = float(input("Enter second number: "))

    if op == "+":
        print("Result:", a + b)
    elif op == "-":
        print("Result:", a - b)
    elif op == "*":
        print("Result:", a * b)
    elif op == "/":
        print("Result:", a / b)
    else:
        print("Invalid operator")

    break'''
a = int(input("Enter number: "))
r = 0

while a > 0:
    digit = a % 10
    r += digit
    a //= 10

print("Sum of digits:", r)'''

'''n = int(input("Enter number: "))
reverse = 0
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n //= 10

print("Reversed number:", reverse)'''

'''a = int(input("Enter number: "))

num = a
t = 0

while num > 0:
    digit = num % 10
    t = t + digit ** 3
    num = num // 10

if t == a:
    print("Armstrong number")
else:
    print("Not Armstrong number")'''
    

n = int(input("Enter how many terms: "))

'''a, b = 0, 1
for i in range(n):
    print(a, end=" ")
    a, b = b, a + b'''
    
students = {}

def add_student():
    roll = input("Enter roll number: ")
    name = input("Enter name: ")
    marks = float(input("Enter marks: "))
    students[roll] = {"name": name, "marks": marks}

def view_students():
    for roll, data in students.items():
        print(roll, data["name"], data["marks"])

def search_student():
    roll = input("Enter roll number: ")
    if roll in students:
        print(students[roll])
    else:
        print("Not found")

def average_marks():
    total = sum(s["marks"] for s in students.values())
    print("Average:", total / len(students))

while True:
    print("\n1.Add 2.View 3.Search 4.Average 5.Exit")
    choice = int(input("Choose: "))

    if choice == 1:
        add_student()
    elif choice == 2:
        view_students()
    elif choice == 3:
        search_student()
    elif choice == 4:
        average_marks()
    elif choice == 5:
        break'''
