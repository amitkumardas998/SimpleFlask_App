from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def index():
    # This renders the HTML form you provided
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    # This captures the data from the form fields
    username = request.form.get('username')
    age = request.form.get('age')
    return f"<h1>Data Received!</h1><p>Hello {username}, you are {age} years old.</p>"

if __name__ == '__main__':
    app.run()
