from flask import Flask

def create_app():
    app = Flask(__name__)

    from .main.routes import main
    from .auth.auth import auth
    from .calculator.routes import calculator

    app.register_blueprint(main)
    app.register_blueprint(auth)
    app.register_blueprint(calculator)

    return app