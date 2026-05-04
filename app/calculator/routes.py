from flask import Blueprint, render_template, request
from .util import calculate_capex

calculator = Blueprint('calculator', __name__)

@calculator.route("/calculate", methods=['GET', 'POST'])
def calculate():
    return render_template("index.html")

@calculator.route("/result", methods=['POST'])
def result():
    # Pull form values
    company_type = request.form.get('company_type')
    generator    = request.form.get('generator')
    hours        = float(request.form.get('hours', 0))
    load         = float(request.form.get('load', 0))
    fuel_cost    = float(request.form.get('fuel_cost', 0))

    # Basic calculations
    daily_energy   = round(hours * load, 2)
    monthly_energy = round(daily_energy * 30, 2)

    # Fuel consumption: diesel ~0.25L/kWh, petrol ~0.30L/kWh, gas ~0.20L/kWh
    fuel_rate = {'diesel': 0.25, 'petrol': 0.30, 'gas': 0.20}.get(generator, 0.25)
    daily_fuel    = round(daily_energy * fuel_rate, 2)
    daily_cost    = round(daily_fuel * fuel_cost, 2)
    monthly_cost  = round(daily_cost * 30, 2)

    # Solar sizing (assume 4.5 peak sun hours in Nigeria)
    # differs for different regions 4 in lagos and higher in the North
    solar_size = round(load / 4.5, 2)

    # CO2 savings: diesel ~2.68 kg CO2/litre
    co2_saved = round(daily_fuel * 30 * 2.68, 2)

    # Simple payback (assume solar install cost ~₦500k per kWp)
    install_cost = solar_size * 500_000
    payback = round(install_cost / monthly_cost, 1) if monthly_cost > 0 else 0

    result = {
        'daily_energy':   daily_energy,
        'monthly_energy': monthly_energy,
        'daily_fuel':     daily_fuel,
        'daily_cost':     f'{daily_cost:,.0f}',
        'monthly_cost':   f'{monthly_cost:,.0f}',
        'solar_size':     solar_size,
        'co2_saved':      co2_saved,
        'payback':        payback,
    }

    return render_template("index.html", result=result)