from flask import Flask, render_template, request, redirect
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)  
    title = db.Column(db.String, nullable=False)

    def __repr__(self) -> str:
        return f"<Todo {self.id}: {self.title}>"

@app.route("/", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form['title'].strip()

        if title:
            todo = Todo(title=title)
            db.session.add(todo)
            db.session.commit()

    allTodo = Todo.query.all()
    return render_template("index.html", allTodo=allTodo)

@app.route("/delete/<int:id>")
def delete(id):
    todo = Todo.query.filter_by(id=id).first()
    db.session.delete(todo)
    db.session.commit()
    return redirect("/")

@app.route("/update/<int:id>", methods=["GET", "POST"])
def update(id):
    if request.method == "POST":
        title = request.form['title']
        todo = Todo.query.filter_by(id=id).first()
        todo.title = title
        db.session.add(todo)
        db.session.commit()
        return redirect("/")

    todo = Todo.query.filter_by(id=id).first()
    return render_template("update.html", todo=todo)
    

if __name__ == "__main__":
    app.run(debug=True)
