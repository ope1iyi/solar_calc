from flask import Blueprint, render_template, request
from .util import calculate_capex

calculator = Blueprint('calculator', __name__)

CAPEX = None
NPV = None
IRR = None

@calculator.route("/calculate", methods=['POST', 'GET'])
def calculate():

    return render_template("index.html")


@calculator.route("/result", methods=['POST'])
def result():
    return render_template("result.html")