#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Sun Jun 22 18:53:56 2025
@author: anushree
"""

from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('movies.db')
    conn.row_factory = sqlite3.Row
    return conn

@app.route('/', methods=['GET', 'POST'])
def index():
    conn = get_db_connection()
    movies = conn.execute('SELECT id, title FROM movies ORDER BY title').fetchall()
    selected = None

    if request.method == 'POST':
        movie_id = request.form['movie_id']
        selected = conn.execute('SELECT * FROM movies WHERE id = ?', (movie_id,)).fetchone()

    conn.close()
    return render_template('index.html', movies=movies, selected=selected)

if __name__ == '__main__':
    app.run(debug=True)
