
from flask import Flask, render_template

# Create the Flask application
app = Flask(__name__)

# Home page route
@app.route("/")
def home():
    return render_template("index.html")


# Start the frontend server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
