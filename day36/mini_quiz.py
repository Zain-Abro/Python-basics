questions = {
    "Capital of Pakistan?": "Islamabad",
    "Python keyword for a function?": "def",
}

score = 0
for question, answer in questions.items():
    if input(question + " ").strip().lower() == answer.lower():
        score += 1

print(f"Final score: {score}/{len(questions)}")
