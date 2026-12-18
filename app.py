from flask import Flask, render_template, request, redirect, url_for
from database import Session, User, init_db

app = Flask(__name__)

init_db()

@app.route("/")
def index():
    with Session() as session:
        users = session.query(User).order_by(User.id).all()
        return render_template("index.html", users=users)

@app.route("/add", methods=["POST"])
def add_user():
    name = request.form.get("name", "").strip()

    if name and len(name) <= 100:
        with Session() as session:
            session.add(User(name=name))
            session.commit()

    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
