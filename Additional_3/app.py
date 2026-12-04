from flask import Flask, render_template, redirect, url_for, flash
from werkzeug.utils import secure_filename
from models import db, Profile
from forms import ProfileForm
import os

app = Flask(__name__)

app.config["SECRET_KEY"] = "secret-key"
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///profiles.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

upload_folder = os.path.join(app.root_path, 'static', 'uploads')
os.makedirs(upload_folder, exist_ok=True)

UPLOAD_FOLDER = "static/uploads"
app.config["UPLOAD_FOLDER"] = UPLOAD_FOLDER

db.init_app(app)

with app.app_context():
    db.create_all()


@app.route("/", methods=["GET", "POST"])
def profile():
    form = ProfileForm()
    latest_profile = (
        Profile.query.order_by(Profile.id.desc()).first()
    )

    if form.validate_on_submit():
        image = form.image.data

        filename = secure_filename(image.filename)

        image.save(
            os.path.join(
                app.config["UPLOAD_FOLDER"],
                filename
            )
        )

        new_profile = Profile(
            display_name=form.display_name.data,
            image_filename=filename
        )

        db.session.add(new_profile)
        db.session.commit()

        flash(
            "Profile updated successfully!",
            "success"
        )

        return redirect(url_for("profile"))

    return render_template(
        "profile.html",
        form=form,
        profile=latest_profile
    )


if __name__ == "__main__":
    app.run(debug=True)
