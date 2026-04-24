

def calculate_capex(load_kw, solar_kw=580):
    return load_kw * solar_kw


def calculate_npv(initial_cost, annual_cashflow, rate=0.1, years=10):
    npv = -initial_cost
    for t in range(1, years + 1): # +1, so that it will add the current year
        npv += annual_cashflow / ((1 + rate) ** t)
    return npv