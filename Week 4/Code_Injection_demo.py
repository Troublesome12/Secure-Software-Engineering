from flask import Flask, request, render_template_string


app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def code_injection():
    result = ''
    if request.method == 'POST':
        user_input = request.form['expression']
        try:
            # Using eval directly on user input is dangerous and should be avoided in production code.
            result = str(eval(user_input))
        except Exception as e:
            result = str(e)
    return render_template_string('''
        <h2>Code Injection Demo (Eval Vulnerability)</h2>
        <form method="POST">
            Calculate (e.g., 1+1): <input name="expression"><br>
            <input type="submit" value="Run">
        </form>
        <pre>{{result}}</pre>
    ''', result=result)

if __name__ == '__main__':
    app.run(debug=True)
