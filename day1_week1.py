
print("===== DAY 1: BASELINE ASSESSMENT =====")

name = input("Enter your name: ")
score = 0

questions = [
    ("Which language is widely used for software development?",
     ["A. Python", "B. HTML", "C. CSS", "D. XML"], "A"),

    ("What is the output of 5 * 4?",
     ["A. 9", "B. 20", "C. 54", "D. 1"], "B"),

    ("Which data structure stores key-value pairs?",
     ["A. List", "B. Tuple", "C. Dictionary", "D. Set"], "C"),

    ("Which statement is used for decision making?",
     ["A. if", "B. print", "C. input", "D. import"], "A"),

    ("Which loop repeats while a condition is true?",
     ["A. for", "B. while", "C. if", "D. break"], "B"),

    ("What is the output of 10 % 3?",
     ["A. 0", "B. 1", "C. 3", "D. 10"], "B")
]

for question, options, answer in questions:
    print("\n" + question)

    for option in options:
        print(option)

    choice = input("Your answer: ").upper()

    if choice == answer:
        print("Correct!")
        score += 1
    else:
        print("Incorrect!")

print("\n===== BASELINE RESULTS =====")
print("Name:", name)
print("Total Questions:", len(questions))
print("Correct Answers:", score)
print("Score:", round(score / len(questions) * 100, 2), "%")
print("Day 1 assessment completed!")
