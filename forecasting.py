import numpy as np

def forecast_demand(sales):
    # 10% projected growth
    forecast = sales * 1.10
    return round(forecast)

