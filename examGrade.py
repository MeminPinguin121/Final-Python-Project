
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
        "answers": ["A", "C"],  # <---These are the correct answers
    },

]

# The user starts with 0 points
# +5 points for each correct choice, -5 points for each wrong choice
score = 0
