# Quiz App

A simple quiz application built with Flask, HTML, CSS, JavaScript, and local JSON data storage. This project is suitable for a CSE minor project.

## Project Structure

- `app.py` - Flask application code
- `questions.json` - local quiz data file
- `requirements.txt` - Python dependency list
- `templates/` - HTML pages
- `static/style.css` - plain styling
- `static/script.js` - basic JavaScript file

## Setup Instructions

1. Install Python 3.10 or newer.
2. Open a terminal in the project folder.
3. Create a virtual environment (optional but recommended):
   - `python -m venv venv`
   - `venv\Scripts\activate`
4. Install dependencies:
   - `pip install -r requirements.txt`
5. Run the application:
   - `python app.py`
6. Open a browser and go to:
   - `http://127.0.0.1:5000/`

## Features

- Home page with total number of quiz questions
- Quiz page with multiple-choice questions
- Result page showing score and correct answers
- Local data storage in `questions.json`
- Simple design with a light color scheme

## Project Explanation

This quiz app uses Flask to serve HTML pages and handle quiz submissions. Questions are stored in a JSON file and loaded by the Python backend. When the user submits answers, the application compares them with correct answers and displays the result.

## Viva Questions and Answers

1. What is Flask used for?
   - Flask is a lightweight Python web framework used to build web applications.

2. Why is quiz data stored in JSON?
   - JSON is simple and easy to use for local storage without a database.

3. How does the app calculate the score?
   - The app compares each selected answer with the correct answer in the JSON data.

4. Which files contain the UI design?
   - `templates/*.html` and `static/style.css` contain the UI.

5. What are the main routes in this app?
   - `/` for the home page and `/quiz` for the quiz page and submission handling.
