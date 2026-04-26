from flask import Flask, render_template, request, session, redirect, url_for

app = Flask(__name__)
app.secret_key = "pak_quiz_final_project"

questions = [
    {
        "question": "What is the capital of Pakistan?",
        "options": ["Karachi", "Lahore", "Islamabad", "Quetta"],
        "answer": "Islamabad"
    },
    {
        "question": "Who is the founder of Pakistan?",
        "options": ["Allama Iqbal", "Quaid-e-Azam", "Sir Syed", "Liaquat Ali Khan"],
        "answer": "Quaid-e-Azam"
    },
    {
        "question": "What is the national language of Pakistan?",
        "options": ["Punjabi", "Sindhi", "Urdu", "Pashto"],
        "answer": "Urdu"
    },
    {
        "question": "Which is the national animal of Pakistan?",
        "options": ["Lion", "Tiger", "Markhor", "Deer"],
        "answer": "Markhor"
    }
]

@app.route('/')
def index():
    session['score'] = 0
    session['q_index'] = 0
    return render_template("index.html")

@app.route('/quiz', methods=['GET', 'POST'])
def quiz():

    if request.method == 'POST':
        selected = request.form.get('answer')
        index = session['q_index']

        if selected == questions[index]['answer']:
            session['score'] += 1

        session['q_index'] += 1

    if session['q_index'] >= len(questions):
        return redirect(url_for('result'))

    q = questions[session['q_index']]

    return render_template(
        "quiz.html",
        q=q,
        num=session['q_index'] + 1,
        total=len(questions)
    )

@app.route('/result')
def result():

    score = session.get('score', 0)
    total = len(questions)

    percent = int((score / total) * 100)

    if percent >= 80:
        grade = "A (Excellent 🇵🇰)"
    elif percent >= 60:
        grade = "B (Good 👍)"
    else:
        grade = "C (Needs Improvement 📚)"

    return render_template(
        "result.html",
        score=score,
        total=total,
        percent=percent,
        grade=grade
    )

if __name__ == "__main__":
    app.run(debug=True)