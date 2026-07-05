from flask import Flask, render_template, request
import sqlite3

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/add', methods=['POST'])
def add():

    name = request.form['name']
    email = request.form['email']
    phone = request.form['phone']

    conn = sqlite3.connect('data.db')
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM users WHERE email=?",
        (email,)
    )

    existing_user = cursor.fetchone()

    if existing_user:
        conn.close()
        return "Duplicate Data Found"

    cursor.execute(
        "INSERT INTO users(name,email,phone) VALUES(?,?,?)",
        (name,email,phone)
    )

    conn.commit()
    conn.close()

    return "Data Added Successfully"

if __name__ == '__main__':
    app.run(debug=True)