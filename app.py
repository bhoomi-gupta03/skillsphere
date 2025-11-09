from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['POST'])
def login():
    user = request.form['username']
    pwd = request.form['password']
    return f"Welcome, {user}! (Password: {pwd})"
    # For real apps, NEVER show or print passwords!

if __name__ == "__main__":
    app.run(debug=True)

