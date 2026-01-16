from flask import Flask, render_template, request
from questions import QUESTIONS

app = Flask(__name__)

OPTIONS = {
    "Never": 0,
    "Sometimes": 1,
    "Often": 2
}

@app.route('/')
def home():
    return render_template('home.html')


@app.route('/questionnaire')
def questionnaire():
    return render_template('questionnaire.html', questions=QUESTIONS)


@app.route('/result', methods=['POST'])
def result():
    # Collect all radio button answers
    answers = list(request.form.values())  # ['Never', 'Sometimes', 'Often', ...]

    # Convert answers to numeric score
    score = sum(OPTIONS.get(a, 0) for a in answers)

    # Determine result level
    if score <= 10:
        result_text = "Mild Distress – Most symptoms are mild and manageable."
        color = "green"
        recommendation = "Keep maintaining healthy habits and self-care routines."
    elif 11 <= score <= 20:
        result_text = "Moderate Distress – Symptoms are noticeable and affecting your wellbeing."
        color = "yellow"
        recommendation = "Consider talking to a counselor or trusted person for support."
    else:
        result_text = "Severe Distress – Strong symptoms are present; high emotional strain."
        color = "red"
        recommendation = "Seeking professional support is recommended."

    return render_template(
        'result.html',
        score=score,
        result_text=result_text,
        color=color,
        recommendation=recommendation
    )


@app.route('/wellbeing')
def wellbeing():
    return render_template('wellbeing.html')


if __name__ == '__main__':
    app.run(debug=True)
