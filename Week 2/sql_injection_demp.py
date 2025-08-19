from flask import Flask, request, render_template_string
import sqlite3

app = Flask(__name__)

# initial database
def init_db():
    conn = sqlite3.connect('users.db')
    c = conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)')
    c.execute('DELETE FROM users')
    # initial database
    c.execute('INSERT INTO users VALUES ("admin", "admin123")')
    c.execute('INSERT INTO users VALUES ("user1", "password1")')
    c.execute('INSERT INTO users VALUES ("user2", "password2")')
    conn.commit()
    conn.close()

@app.route('/', methods=['GET', 'POST'])
def login():
    message = ''
    users = []
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = sqlite3.connect('users.db')
        c = conn.cursor()
        # SQL Injection Vulnerable Query
        query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
        # query = f"SELECT * FROM users WHERE username=? AND password=?", (username, password)
        print(f"Executing Query: {query}")
        c.execute(query)
        result = c.fetchall()
        if result:
            message = 'Login Successful!'
            users = result
        else:
            message = 'Login Failed!'
        conn.close()
    return render_template_string('''
        <h2>Login</h2>
        <form method="POST">
            Username: <input name="username"><br>
            Password: <input name="password" type="password"><br>
            <input type="submit" value="Login">
        </form>
        <p>{{message}}</p>
        {% if users %}
            <h3>Retrieved Users:</h3>
            <ul>
            {% for user in users %}
                <li>Username: {{ user[0] }}, Password: {{ user[1] }}</li>
            {% endfor %}
            </ul>
        {% endif %}
    ''', message=message, users=users)

if __name__ == '__main__':
    init_db()
    app.run(debug=True)