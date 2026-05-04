from flask import Blueprint, render_template, request


main = Blueprint('main', __name__)

'''
General routes like home and dashboard
'''

@main.route("/")
def home():
    return render_template("home.html")

@main.errorhandler(404)
def page_not_found():
    return "page not found"

