from flask import Flask, render_template, request

app = Flask(__name__,template_folder='template')

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    username = request.form['username']
    age = request.form['age']
    return render_template('output.html', username=username, age=age)

if __name__ == '__main__':
    app.run(debug=True)