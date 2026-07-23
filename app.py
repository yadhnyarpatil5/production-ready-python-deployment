from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Week 11 Deployment Project!"

@app.route("/about")
def about():
    return "This is a simple Flask application for my internship."

@app.route("/health")
def health():
    return "Application is running successfully."

if __name__ == "__main__":
    app.run(debug=True)