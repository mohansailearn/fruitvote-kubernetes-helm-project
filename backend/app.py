
from flask import Flask, jsonify, request
from flask_cors import CORS
from db import get_db_connection

# Create the Flask application
app = Flask(__name__)

# Allow requests from our frontend
CORS(app, resources={
    r"/*": {
        "origins": [
            "http://127.0.0.1:5000",
            "http://localhost:5000"
        ]
    }
})


# Health check API
@app.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "FruitVote Backend API"
    }), 200


# Voting API
@app.route("/vote", methods=["POST"])
def vote():

    # Read incoming JSON data
    data = request.get_json()
    fruit = data.get("fruit") if data else None

    # Validate the fruit
    if fruit not in ["apple", "mango"]:
        return jsonify({
            "error": "Invalid fruit. Choose apple or mango."
        }), 400

    # Connect to PostgreSQL
    connection = get_db_connection()
    cursor = connection.cursor()

    # Insert vote into database
    cursor.execute(
        "INSERT INTO votes (fruit) VALUES (%s)",
        (fruit,)
    )

    # Save the transaction
    connection.commit()

    # Close database resources
    cursor.close()
    connection.close()

    # Return success response
    return jsonify({
        "message": "Vote submitted successfully!",
        "fruit": fruit
    }), 201


# Results API
@app.route("/results", methods=["GET"])
def results():

    connection = get_db_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT fruit, COUNT(*) FROM votes GROUP BY fruit"
    )

    rows = cursor.fetchall()

    cursor.close()
    connection.close()

    # Convert database results into JSON
    vote_counts = {
        "apple": 0,
        "mango": 0
    }

    for fruit, count in rows:
        vote_counts[fruit] = count

    return jsonify(vote_counts), 200


# Start the backend server
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001, debug=True)

# Docker cache expriment -source code updated
