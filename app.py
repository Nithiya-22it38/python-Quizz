# ============================================================
#  Python Quiz App - Flask Backend
#  Run:  pip install flask  →  python app.py
#  Open: http://localhost:5000
# ============================================================

from flask import Flask, render_template, request, jsonify
import random

app = Flask(__name__)

# ============================================================
#  QUESTIONS  (answer = index of correct option: 0=A 1=B 2=C 3=D)
# ============================================================
QUESTIONS = [
    {
        "id": 1,
        "question": "Who created Python?",
        "options": ["James Gosling", "Guido van Rossum", "Dennis Ritchie", "Linus Torvalds"],
        "answer": 1,
        "explanation": "Python was created by Guido van Rossum, first released in 1991."
    },
    {
        "id": 2,
        "question": "What symbol is used for comments in Python?",
        "options": ["//", "/*", "#", "--"],
        "answer": 2,
        "explanation": "The # symbol is used to write comments in Python."
    },
    {
        "id": 3,
        "question": "How do you print 'Hello' in Python?",
        "options": ["echo 'Hello'", "console.log('Hello')", "print('Hello')", "printf('Hello')"],
        "answer": 2,
        "explanation": "print() is the built-in function to display output in Python."
    },
    {
        "id": 4,
        "question": "What is the correct file extension for Python files?",
        "options": [".pt", ".pyt", ".py", ".python"],
        "answer": 2,
        "explanation": "Python source files always use the .py extension."
    },
    {
        "id": 5,
        "question": "Which keyword defines a function in Python?",
        "options": ["function", "func", "def", "define"],
        "answer": 2,
        "explanation": "'def' is used to define functions. Example: def my_func():"
    },
    {
        "id": 6,
        "question": "What type is: x = 10 ?",
        "options": ["str", "float", "int", "bool"],
        "answer": 2,
        "explanation": "10 is a whole number, so it is of type int (integer)."
    },
    {
        "id": 7,
        "question": "What type is: name = 'Python' ?",
        "options": ["int", "str", "list", "float"],
        "answer": 1,
        "explanation": "Text enclosed in quotes is of type str (string)."
    },
    {
        "id": 8,
        "question": "Which creates an empty list?",
        "options": ["list = {}", "list = ()", "list = []", "list = <>"],
        "answer": 2,
        "explanation": "Square brackets [] are used to create a list."
    },
    {
        "id": 9,
        "question": "What is the output of: print(2 ** 3) ?",
        "options": ["6", "8", "9", "5"],
        "answer": 1,
        "explanation": "** is the power operator. 2**3 = 2×2×2 = 8."
    },
    {
        "id": 10,
        "question": "Which operator checks if two values are equal?",
        "options": ["=", "=>", "==", "!="],
        "answer": 2,
        "explanation": "== checks equality. Single = is for assignment only."
    },
    {
        "id": 11,
        "question": "How do you find the length of a string?",
        "options": ["s.size()", "len(s)", "s.length()", "count(s)"],
        "answer": 1,
        "explanation": "The built-in len() function returns the number of characters."
    },
    {
        "id": 12,
        "question": "What is the output of: print('Hello'[0]) ?",
        "options": ["H", "e", "o", "Hello"],
        "answer": 0,
        "explanation": "String indexing starts at 0. 'Hello'[0] gives 'H'."
    },
    {
        "id": 13,
        "question": "Which keyword is used for a loop?",
        "options": ["while", "loop", "for", "Both A and C"],
        "answer": 3,
        "explanation": "Both 'for' and 'while' are loop keywords in Python."
    },
    {
        "id": 14,
        "question": "How do you add an item to the end of a list?",
        "options": ["list.add()", "list.insert()", "list.append()", "list.push()"],
        "answer": 2,
        "explanation": "append() adds a new item to the end of a list."
    },
    {
        "id": 15,
        "question": "What does the % operator return?",
        "options": ["Division result", "Remainder", "Percentage", "Power"],
        "answer": 1,
        "explanation": "% is the modulus operator — it gives the remainder. 10 % 3 = 1."
    },
    {
        "id": 16,
        "question": "Which data type stores True or False?",
        "options": ["int", "str", "bool", "float"],
        "answer": 2,
        "explanation": "The bool (boolean) data type stores only True or False."
    },
    {
        "id": 17,
        "question": "What does pip stand for?",
        "options": ["Python Install Package", "Pip Installs Packages", "Python Index Package", "Package Install Protocol"],
        "answer": 1,
        "explanation": "pip is a recursive acronym: 'Pip Installs Packages'."
    },
    {
        "id": 18,
        "question": "Which is used to take input from the user?",
        "options": ["scan()", "read()", "input()", "get()"],
        "answer": 2,
        "explanation": "input() reads a line of text entered by the user."
    },
    {
        "id": 19,
        "question": "What is the output of: print(10 % 3) ?",
        "options": ["3", "1", "0", "3.33"],
        "answer": 1,
        "explanation": "10 divided by 3 = 3 remainder 1. So 10 % 3 = 1."
    },
    {
        "id": 20,
        "question": "Which method converts a string to uppercase?",
        "options": ["s.lower()", "s.upper()", "s.capitalize()", "s.title()"],
        "answer": 1,
        "explanation": "s.upper() converts all characters in the string to uppercase."
    },
]

# ============================================================
#  ROUTES
# ============================================================

@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/questions")
def get_questions():
    # Pick 10 random questions
    selected = random.sample(QUESTIONS, 10)
    # Remove the answer before sending to browser
    safe = [{"id": q["id"], "question": q["question"], "options": q["options"]} for q in selected]
    return jsonify({"questions": safe})


@app.route("/api/submit", methods=["POST"])
def submit_quiz():
    data = request.get_json()
    answers = data.get("answers", {})   # { "question_id": chosen_index }

    q_map = {q["id"]: q for q in QUESTIONS}
    score, results = 0, []

    for qid_str, user_choice in answers.items():
        q = q_map.get(int(qid_str))
        if q:
            correct = q["answer"]
            ok = (user_choice == correct)
            if ok:
                score += 1
            results.append({
                "question":       q["question"],
                "options":        q["options"],
                "user_answer":    user_choice,
                "correct_answer": correct,
                "is_correct":     ok,
                "explanation":    q["explanation"]
            })

    total = len(answers)
    pct   = round((score / total) * 100) if total else 0
    grade = "Excellent 🏆" if pct >= 90 else "Good 👍" if pct >= 70 else "Average 📚" if pct >= 50 else "Keep Practising 💪"

    return jsonify({"score": score, "total": total, "percentage": pct, "grade": grade, "results": results})


if __name__ == "__main__":
    app.run(debug=True, port=5000)