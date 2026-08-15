import os
import json
from flask import Flask, render_template, request

app = Flask(__name__)
DATA_FILE = 'questions.json'


def load_questions():
    if not os.path.exists(DATA_FILE):
        default_questions = [
            {
                'id': 'q1',
                'text': 'Which language is used to build this quiz app?',
                'options': ['Python', 'Java', 'C++', 'PHP'],
                'answer': 'Python'
            },
            {
                'id': 'q2',
                'text': 'Flask is a framework for which language?',
                'options': ['JavaScript', 'Python', 'Ruby', 'C#'],
                'answer': 'Python'
            },
            {
                'id': 'q3',
                'text': 'What is the correct HTML tag for a paragraph?',
                'options': ['<para>', '<p>', '<text>', '<paragraph>'],
                'answer': '<p>'
            },
            {
                'id': 'q4',
                'text': 'Which file stores the question data locally?',
                'options': ['quiz.json', 'data.json', 'questions.json', 'answers.json'],
                'answer': 'questions.json'
            },
            {
                'id': 'q5',
                'text': 'Which CSS property changes text color?',
                'options': ['font-size', 'color', 'padding', 'margin'],
                'answer': 'color'
            }
        ]
        with open(DATA_FILE, 'w', encoding='utf-8') as file:
            json.dump(default_questions, file, indent=2)
        return default_questions

    with open(DATA_FILE, 'r', encoding='utf-8') as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


@app.route('/')
def index():
    questions = load_questions()
    return render_template('index.html', total=len(questions))


@app.route('/quiz', methods=['GET', 'POST'])
def quiz():
    questions = load_questions()
    if request.method == 'POST':
        user_answers = request.form
        results = []
        score = 0

        for question in questions:
            selected = user_answers.get(question['id'], '')
            is_correct = selected == question['answer']
            if is_correct:
                score += 1
            results.append({
                'text': question['text'],
                'selected': selected,
                'correct': question['answer'],
                'is_correct': is_correct
            })

        return render_template('result.html', score=score, total=len(questions), results=results)

    return render_template('quiz.html', questions=questions)


if __name__ == '__main__':
    app.run(debug=True)
