from flask import Flask, request, jsonify
import sqlite3
app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('todos.db')
    conn.execute('CREATE TABLE IF NOT EXISTS todos (id INTEGER PRIMARY KEY, title TEXT)')
    conn.close()
@app.route('/todos', methods=['GET'])
def get_todos():
    conn = sqlite3.connect('todos.db')
    cur = conn.cursor()
    cur.execute("SELECT * FROM todos")
    rows = [{"id": r[0], "title": r[1]} for r in cur.fetchall()]
    conn.close()
    return jsonify(rows)
@app.route('/todos', methods=['POST'])
def add_todo():
    data = request.json
    conn = sqlite3.connect('todos.db')
    conn.execute("INSERT INTO todos (title) VALUES (?)", (data['title'],))
    conn.commit()
    conn.close()
    return jsonify({"message": "Todo added via REST API"}), 201
if __name__ == '__main__':
    init_db()
    app.run(host='0.0.0.0', port=5000)
