import os
import mariadb
from dotenv import load_dotenv
from flask import Flask, render_template, jsonify, request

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
	conn = get_database()

	try:
		with conn.cursor() as cursor:
			cursor.execute("SELECT id, ip_adress, created_at FROM visits ORDER BY id")
			cursor.execute("INSERT INTO visits (ip_adress) VALUES (%s)", (request.remote_addr,))

			visits = cursor.execute("SELECT COUNT(*) FROM visits")
			values = cursor.fetchone()

			conn.commit()
			return render_template("index.html", visits=values[0] + 1)

	finally:
		conn.close()

	return render_template("index.html")

if __name__ == "__main__":
	app.run(host="0.0.0.0", port="5000")
