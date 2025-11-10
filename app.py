from flask import Flask, render_template, request, redirect, url_for, session
import random

app = Flask(__name__)
app.secret_key = "quiz_secret"

from questions import QUESTIONS

@app.route("/")
def start():
    categories = sorted(set(q["category"] for q in QUESTIONS))
    return render_template("start.html", categories=categories)

@app.route("/start_quiz", methods=["POST"])
def start_quiz():
    category = request.form.get("category")
    difficulty = request.form.get("difficulty")
    filtered = [q for q in QUESTIONS if q["category"] == category and q["difficulty"] == difficulty]
    if len(filtered) < 5:
        return "Not enough questions for this selection."
    session["questions"] = random.sample(filtered, 5)
    session["score"] = 0
    session["current_q"] = 0
    return redirect(url_for("quiz"))

@app.route("/quiz")
def quiz():
    current_q = session["current_q"]
    questions = session["questions"]
    if current_q >= len(questions):
        return redirect(url_for("result"))
    q = questions[current_q]
    return render_template("quiz.html", question=q, qnum=current_q+1, total=len(questions))

@app.route("/confirm", methods=["POST"])
def confirm():
    selected = request.form.get("option")
    current_q = session["current_q"]
    questions = session["questions"]
    correct = questions[current_q]["answer"]

    # ✅ Handle timeout case
    if selected and selected == correct:
        session["score"] += 1
    # If selected is "no_answer" or wrong, score stays the same

    session["current_q"] += 1
    return redirect(url_for("quiz"))

@app.route("/result")
def result():
    score = session["score"]
    total = len(session["questions"])
    return render_template("result.html", score=score, total=total)

if __name__ == "__main__":
    app.run(debug=True)
