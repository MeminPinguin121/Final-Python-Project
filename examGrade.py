
# First Im using a list to keep the questions in order from first to last.

exam = [
    {
        #First question:
        "question": "Which of these are programming languages?",

        # The list of choices the user can make:
        "choices": {
            "A": "Python",
            "B": "HTML",
            "C": "C++",
        },
        "answers": "AC",  # <---These are the correct answers
    },
    {
        "question": "Which of these are data types in Python?",
        "choices": {
            "A": "function",
            "B": "boolean",
            "C": "string",
        },
        "answers": "BC",
    },
    {
        "question": "Which of these are built-in Python keywords?",
        "choices": {
            "A": "if",
            "B": "print",
            "C": "else",
        },
        "answers": "AC",
    },
]

# The user starts with 0 points
# +5 points for each correct choice, -5 points for each wrong choice
score = 0

max_score = 50

#first message that appears when starting the exam, i might also add instructions about the exam here later:
print("Welcome to the Python Exam!")
print("Scoring: +5 per right answer, -5 per wrong answer.")

# ---question 1---
# Grabs the first question dictionary (index 0) from the `exam` list.
q1 = exam[0]

# This is important, the code needs a way to access the values inside the first question 'q1' so in order for the program to know where they are, they need to be called inside the square brackets using the same key name listed inside the exam list.
print("Question 1:", q1["question"])
print (" A:", q1["choices"]["A"])
print (" B:", q1["choices"]["B"])
print (" C:", q1["choices"]["C"])

#The user needs to type the asnwer and press enter to move to the next question.
ans1 = input("Your answer(s): ")

if ans1 == q1 ["answers"]:
    print("All Correct! +10 points")
    score += 10 
elif ans1 == "A" or ans1 == "C":
    print("One correct answer! +5 points")
    score += 5
elif ans1 == "B" or ans1 == "AB" or ans1 == "BC" or ans1 == "ABC":
    print("Wrong choice(s) picked! -5 points")
    score -=5
else:
    print("Invalid Input. 0 points")


# ---question 2---
# Grabs the second question dictionary (index 1) from `exam`.
q2 = exam[1]

print("Question 2:", q2["question"])
print("  A:", q2["choices"]["A"])
print("  B:", q2["choices"]["B"])
print("  C:", q2["choices"]["C"])

ans2 = input("Your answer(s):")

if ans2 == q2["answers"]:
    print("All Correct! +10 points")
    score += 10
elif ans2 == "A" or ans2 == "B":
    print("One right answer (A or B)! +5 points")
    score += 5
elif ans2 == "C" or ans2 == "AC" or ans2 == "BC" or ans2 == "ABC":
    print("Wrong choice(s) picked! -5 points")
    score -= 5
else:
    print("Invalid input. 0 points")


# ---question 3---
# Grabs the third question dictionary (index 2) from `exam`.
q3 = exam[2]

print("Question 3:", q2["question"])
print("  A:", q3["choices"]["A"])
print("  B:", q3["choices"]["B"])
print("  C:", q3["choices"]["C"])

ans3 = input("Your answer(s):")

if ans3 == q3["answers"]:
    print("All Correct! +10 points")
    score += 10
elif ans3 == "A" or ans3 == "B":
    print("One right answer (A or B)! +5 points")
    score += 5
elif ans3 == "C" or ans3 == "AC" or ans3 == "BC" or ans3 == "ABC":
    print("Wrong choice(s) picked! -5 points")
    score -= 5
else:
    print("Invalid input. 0 points")


print("Exam complete!")
print(f"Final Score: {score} out of {max_score} points.")