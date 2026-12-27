Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.

print("===== DAY 4: LOGIC BUILDING =====")

# Exercise 1: Even or Odd
print("\n1. EVEN OR ODD")

n = int(input("Enter a number: "))

if n % 2 == 0:
    print("Even Number")
else:
    print("Odd Number")


# Exercise 2: Largest of Three Numbers
print("\n2. LARGEST NUMBER")

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# Exercise 3: Grade Calculator
print("\n3. GRADE CALCULATOR")

marks = int(input("Enter marks (0-100): "))

... if marks < 0 or marks > 100:
...     print("Invalid marks")
... elif marks >= 90:
...     print("Grade: A")
... elif marks >= 75:
...     print("Grade: B")
... elif marks >= 60:
...     print("Grade: C")
... elif marks >= 50:
...     print("Grade: D")
... else:
...     print("Grade: F")
... 
... 
... # Exercise 4: Multiplication Table
... print("\n4. MULTIPLICATION TABLE")
... 
... n = int(input("Enter a number: "))
... 
... for i in range(1, 11):
...     print(n, "x", i, "=", n * i)
... 
... 
... # Exercise 5: Sum of Natural Numbers
... print("\n5. SUM OF NATURAL NUMBERS")
... 
... n = int(input("Enter the limit: "))
... 
... if n < 1:
...     print("Enter a positive number")
... else:
...     total = 0
... 
...     for i in range(1, n + 1):
...         total += i
... 
...     print("Sum:", total)
... 
... print("\nAll five exercises completed!")
