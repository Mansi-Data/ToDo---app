from flask import Flask ,request , redirect
import sqlite3

conn = sqlite3.connect("tasks.db")
conn.execute("CREATE TABLE IF NOT EXISTS tasks (id INTEGER PRIMARY KEY , name TEXT)")
conn.commit()
conn.close()

app = Flask(__name__)
tasks = ["python" , "build resume"]

@app.route("/") # / --> main page
def home (): # home page
    text = "Hello , How are you ? <br> my task: <br>"
    conn = sqlite3.connect("tasks.db")
    rows = conn.execute("SELECT name FROM tasks").fetchall()
    conn.close()
    for row in rows : # previously for task in tasks :
        text = text + row[0] + "<br>" # row[0] instead of task
    text = text + "<form method='post' action = '/add'><input name = 'task'></button></form>"
    return text
@app.route("/add" , methods = ["POST"])# naya task list me jodta hai
def add ():
    new_task = request.form["task"]
    conn = sqlite3.connect("tasks.db") # previously tasks.append(new_task)
    conn.execute("INSERT INTO tasks (name) VALUES (?)",(new_task,) ) # that last comma tells python that it is a list
    conn.commit()
    conn.close()
    return redirect("/")


app.run(debug=True)