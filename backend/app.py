from flask import Flask
import os
import psycopg2

app = Flask(__name__)

@app.route("/")
def home():
    return "Backend is running!"

@app.route("/db")
def db_check():
    try:
        conn = psycopg2.connect(
            host=os.environ["DB_HOST"],
            user=os.environ["DB_USER"],
            password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"]
        )
        return "DB Connection Successful!"
    except Exception as e:
        return f"DB Error: {e}"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
