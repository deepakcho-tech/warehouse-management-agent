def reorder_point(daily_demand, lead_time):
    safety_stock = daily_demand * 2
    reorder = (daily_demand * lead_time) + safety_stock
    return round(reorder)

def check_stock(current_stock, reorder_level):
    if current_stock < reorder_level:
        return "REORDER REQUIRED"
    else:
        return "Stock OK"

