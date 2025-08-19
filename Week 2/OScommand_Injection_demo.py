from flask import Flask, request, render_template_string
import subprocess
import platform 
# example 1: 127.0.0.1
# example 2:127.0.0.1 && whoami

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def ping():
    result = ''
    if request.method == 'POST':
        ip = request.form['ip']
        # check system type to determine ping command options
        system_type = platform.system()
        if system_type == "Windows":
            # Windows
            command = f"ping {ip}"
        else:
            # Linux/Mac
            command = f"ping -c 2 {ip}"
        
        try:
            # os command injection vulnerability // Shell = True Will execute the string as a command line
            result = subprocess.check_output(command, shell=True, stderr=subprocess.STDOUT, universal_newlines=True)
            # result = subprocess.check_output(command, stderr=subprocess.STDOUT, universal_newlines=True)
        except subprocess.CalledProcessError as e:
            result = e.output
    return render_template_string('''
        <h2>Ping Test (OS Command Injection Demo)</h2>
        <form method="POST">
            IP Address: <input name="ip"><br>
            <input type="submit" value="Ping">
        </form>
        <pre>{{result}}</pre>
    ''', result=result)

if __name__ == '__main__':
    app.run(debug=True)
