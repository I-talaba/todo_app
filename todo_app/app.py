from flask import Flask,request,jsonify,render_template
from db import get_db,init_db

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    return """
    <h1>ToDo App</h1>
    <form action="/add" method="post">
        <input type="text" name="title">
        <button type="submit">Qo'shish</button>
    </form>
    <br>
    <a href="/tasks">Tasklarni ko'rish</a>
    """

@app.route("/tasks")
def tesks_page():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM tasks")
    rows = cur.fetchall()
    conn.close()

    tasks = []
    for row in rows:
        tasks.append({
            'id': row[0],
            'title': row[1],
            'status':row[2]
        })
    return render_template("tasks.html",tasks=tasks)

@app.route("/add",methods=['POST'])
def add_task():
    title = request.form.get("title")

    conn = get_db()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title,status) VALUES (?,?)",(title,"pending"))
    conn.commit()
    conn.close()
    return "<a href='/'>Orqaga</a>"

@app.route("/update/<int:task_id>")
def update_task(task_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET status = 'done' WHERE id = ?",(task_id,))
    conn.commit()
    conn.close()
    return "<a href='/tasks'>Qatish</a>"


@app.route("/delete/<int:task_id>")
def delete_task(task_id):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = ?",(task_id,))
    conn.commit()
    conn.close()
    return "<a href='/tasks'>Qaytish</a>"

if __name__ == "__main__":
    app.run(debug=True)

