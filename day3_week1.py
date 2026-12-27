Python 3.11.9 (tags/v3.11.9:de54cf5, Apr  2 2024, 10:12:12) [MSC v.1938 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> 
... print("===== DAY 3: PYTHON FUNDAMENTALS =====")
... 
... # Getting user input
... name = input("Enter student name: ")
... age = int(input("Enter age: "))
... department = input("Enter department: ")
... 
... # Variables and data types
... marks = float(input("Enter marks: "))
... is_registered = True
... 
... # Display information
... print("\n===== STUDENT INFORMATION =====")
... 
... print("Name:", name)
... print("Age:", age)
... print("Department:", department)
... print("Marks:", marks)
... print("Registration Status:", is_registered)
... 
... # Display data types
... print("\n===== DATA TYPES =====")
... 
... print("Name:", type(name))
... print("Age:", type(age))
... print("Department:", type(department))
... print("Marks:", type(marks))
... print("Registration:", type(is_registered))
... 
... # Simple calculation
... if marks >= 50:
...     print("\nResult: PASS")
... else:
...     print("\nResult: FAIL")
... 
... print("Day 3 completed successfully!")
