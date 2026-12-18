from flask import Flask, render_template
from database import Session, User, init_db

app = Flask(__name__)

init_db()

@app.route("/")
def home():
    with Session() as session:
        users = session.query(User).order_by(User.id).all()

    return render_template("index.html", users=users)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
