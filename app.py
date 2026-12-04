
from flask import Flask, render_template, request
from question_model import generate_questions

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def home():
    questions = []

    if request.method == "POST":
        text = request.form.get("text")
        answer = request.form.get("answer")

        if text and answer:
            question = generate_questions(text, answer)
            questions.append(question)

    return render_template("index.html", questions=questions)


if __name__ == "__main__":
    app.run(debug=True)
