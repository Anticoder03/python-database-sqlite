from flask import Flask, render_template, request, redirect
from db import get_db

app = Flask(__name__)

@app.route("/")
def home():
    db = get_db()
    items = db.execute("SELECT * FROM items").fetchall()
    return render_template("index.html", items=items)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        db = get_db()
        db.execute("INSERT INTO items (name, price) VALUES (?, ?)", (name, price))
        db.commit()
        return redirect("/")
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    db = get_db()
    item = db.execute("SELECT * FROM items WHERE id=?", (id,)).fetchone()

    if request.method == "POST":
        name = request.form["name"]
        price = request.form["price"]
        db.execute("UPDATE items SET name=?, price=? WHERE id=?", (name, price, id))
        db.commit()
        return redirect("/")

    return render_template("edit.html", item=item)

@app.route("/delete/<int:id>")
def delete(id):
    db = get_db()
    db.execute("DELETE FROM items WHERE id=?", (id,))
    db.commit()
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
