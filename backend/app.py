from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

# Configuration for MySQL
db_config = {
    'host': 'db', # This matches the service name in docker-compose
    'user': 'root',
    'password': 'taskpassword',
    'database': 'taskdb'
}

@app.route('/api/status')
def status():
    try:
        conn = mysql.connector.connect(**db_config)
        return jsonify({"status": "connected", "message": "Backend talking to MySQL!"})
    except Exception as e:
        return jsonify({"status": "error", "message": str(e)})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
