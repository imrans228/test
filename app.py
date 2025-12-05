from flask import Flask, render_template

app = Flask(__name__)

@app.route('/')
def index():
    # Renders the index.html file which contains the full application logic 
    # and the AI chat functionality implemented in JavaScript.
    return render_template("index.html")

if __name__ == '__main__':
    # Flask application startup
    app.run(debug=True)