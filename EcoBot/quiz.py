
QUESTIONS = [
    {
        "question": "Which action saves water?",
        "options": [
            "A. Leave the tap running",
            "B. Turn off the tap while brushing",
            "C. Take longer showers"
        ],
        "answer": "B",
        "explanation": "Turning off the tap prevents unnecessary water use."
    },
    {
        "question": "What is a good alternative to a single-use bottle?",
        "options": [
            "A. A reusable water bottle",
            "B. Another disposable bottle",
            "C. No change in habits"
        ],
        "answer": "A",
        "explanation": "Reusable bottles help reduce single-use waste."
    },
    {
        "question": "What should you do with suitable food scraps?",
        "options": [
            "A. Mix them with every waste type",
            "B. Consider composting them",
            "C. Throw them into a river"
        ],
        "answer": "B",
        "explanation": "Composting suitable scraps can reduce organic waste."
    }
]


def check_answer(question_index, choice):
    question = QUESTIONS[question_index]

    if choice.upper().strip() == question["answer"]:
        return True, question["explanation"]

    return False, (
        "Not quite. The correct answer is "
        + question["answer"] + ". "
        + question["explanation"]
    )
