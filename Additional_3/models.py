from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()


class Profile(db.Model):
    __tablename__ = "profiles"

    id = db.Column(
        db.Integer,
        primary_key=True
    )

    display_name = db.Column(
        db.String(100),
        nullable=False
    )

    image_filename = db.Column(
        db.String(255),
        nullable=False
    )

    def __repr__(self):
        return (
            f"<Profile {self.display_name}>"
        )
