import os
import mariadb
from dotenv import load_dotenv
from flask import Flask, request, jsonify, render_template

load_dotenv()
app = Flask(__name__)

def get_database():
    return mariadb.connect(
	host =     os.getenv("DB_HOST"),
	user =     os.getenv("DB_USER"),
	password = os.getenv("DB_PASSWORD"),
	database = os.getenv("DB_NAME")
    )

@app.route("/")
def index():
    return render_template("index.html")

if __name__ == "__main__":
    app.run(debug=True)
