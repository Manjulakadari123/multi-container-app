from flask import Flask, jsonify
import mysql.connector
import os

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is running successfully!"

@app.route("/db")
def database():
    try:
        connection = mysql.connector.connect(
            host=os.getenv("DB_HOST"),
            user=os.getenv("DB_USER"),
            password=os.getenv("DB_PASSWORD"),
            database=os.getenv("DB_NAME")
        )

        cursor = connection.cursor()
        cursor.execute("SELECT VERSION()")
        version = cursor.fetchone()

        cursor.close()
        connection.close()

        return jsonify({
            "message": "Backend connected to MySQL successfully",
            "mysql_version": version[0]
        })

    except Exception as e:
        return jsonify({
            "error": str(e)
        }), 500

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
