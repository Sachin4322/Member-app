from flask import Flask, render_template, request
import mysql.connector

app = Flask(__name__)

db = mysql.connector.connect(
    host="db",
    user="root",
    password="root123",
    database="mpldb"
)

cursor = db.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS members (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(100),
gender VARCHAR(20),
mobile VARCHAR(20),
age INT
)
""")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/save', methods=['POST'])
def save():
    name = request.form['name']
    gender = request.form['gender']
    mobile = request.form['mobile']
    age = request.form['age']

    sql = """
    INSERT INTO members(name,gender,mobile,age)
    VALUES(%s,%s,%s,%s)
    """

    cursor.execute(sql,(name,gender,mobile,age))
    db.commit()

    return "Member Saved Successfully"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)