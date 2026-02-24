import os
from flask import Flask, render_template, redirect, url_for, flash
from dotenv import load_dotenv
from models import db, User
from forms import UserForm
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

load_dotenv()

app = Flask(__name__)

# Config
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY")
app.config["SQLALCHEMY_DATABASE_URI"] = os.getenv("DATABASE_URL")
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def index():
    form = UserForm()

    if form.validate_on_submit():

        new_user = User(
            name=form.name.data,
            email=form.email.data
        )

        try:
            db.session.add(new_user)
            db.session.commit()
            flash("User added successfully!", "success")
        except IntegrityError:
            db.session.rollback()
            flash("Email already exists!", "danger")

        return redirect(url_for("index"))

    users = db.session.execute(select(User)).scalars().all()

    return render_template("index.html", form=form, users=users)


if __name__ == "__main__":
    app.run(debug=True)