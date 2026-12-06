"""Homework 4, Problem 5: web comment board with Flask.

Daniel Farafonov
"""

import csv
import os
from datetime import datetime

from flask import Flask, redirect, render_template, request, session, url_for

app = Flask(__name__)
app.secret_key = b'comment-board-secret-key'

COMMENTS_FILE = os.path.join(app.root_path, 'comments.csv')


def load_comments() -> list:
    """Returns the saved comments as (author, time, hashtags, text) tuples."""
    if not os.path.exists(COMMENTS_FILE):
        return []
    with open(COMMENTS_FILE, 'r', newline='', encoding='utf-8') as csv_file:
        return [tuple(row) for row in csv.reader(csv_file) if row]


def save_comment(author: str, hashtags: str, text: str) -> None:
    """Appends a comment, stamped with the current date and time, to the CSV file."""
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    with open(COMMENTS_FILE, 'a', newline='', encoding='utf-8') as csv_file:
        csv.writer(csv_file).writerow([author, now, hashtags, text])


def parse_hashtags(text: str) -> str:
    """Returns the words in text as comma-separated hashtags, adding a leading '#'."""
    words = text.replace(',', ' ').split()
    return ','.join(word if word.startswith('#') else '#' + word
                    for word in words)


def matches(comment: tuple, author: str, items: list) -> bool:
    """Returns True if comment is by author (if given) and has every search item."""
    comment_author, _, hashtags, text = comment
    if author and author.lower() not in comment_author.lower():
        return False
    tags = hashtags.lower().split(',')
    return all((item.lower() in tags) if item.startswith('#')
               else (item.lower() in text.lower())
               for item in items)


@app.route('/login', methods=['GET', 'POST'])
def login():
    """Asks for the user name and saves it in the session."""
    name = request.form.get('username', '').strip()
    if request.method == 'POST' and name:
        session['username'] = name
        return redirect(url_for('index'))
    return render_template('login.html')


@app.route('/logout')
def logout():
    """Removes the user name from the session."""
    session.pop('username', None)
    return redirect(url_for('login'))


@app.route('/', methods=['GET', 'POST'])
def index():
    """Shows all comments and saves a new comment posted by the form."""
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))
    if request.method == 'POST':
        text = request.form.get('comment', '').strip()
        if text:
            hashtags = parse_hashtags(request.form.get('hashtags', ''))
            save_comment(username, hashtags, text)
        return redirect(url_for('index'))
    return render_template('comments.html', username=username,
                           comments=load_comments()[::-1], searching=False,
                           author='', terms='')


@app.route('/search')
def search():
    """Shows the comments matching the author and search items in the query."""
    username = session.get('username')
    if not username:
        return redirect(url_for('login'))
    author = request.args.get('author', '').strip()
    terms = request.args.get('terms', '').strip()
    items = terms.replace(',', ' ').split()
    found = [c for c in load_comments()[::-1] if matches(c, author, items)]
    return render_template('comments.html', username=username, comments=found,
                           searching=True, author=author, terms=terms)


if __name__ == '__main__':
    app.run(debug=True, port=5001)
