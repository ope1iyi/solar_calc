from . import db


class Company(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    data = db.Column(db.string(10000))