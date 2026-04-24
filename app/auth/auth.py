from flask import Blueprint, render_template, request, flash, url_for, redirect

auth = Blueprint("auth", __name__)

@auth.route("/sign-up")
def signup():
    return render_template("signup.html")

@auth.route("/login", methods=['POST', 'GET'])
def login():
    if request.method == 'POST':
        email = request.form.get("email")
        password = request.form.get("password")

        if not email:
            flash("Enter the correct email")
        return redirect(url_for('calculator.calculate'))
        
    return render_template("login.html")

@auth.route("/logout")
def logout():
    return