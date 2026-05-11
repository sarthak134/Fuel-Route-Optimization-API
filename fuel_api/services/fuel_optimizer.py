import pandas as pd
import math

# Load CSV
fuel_data = pd.read_csv("fuel-prices-for-be-assessment.csv")


# Convert price column safely
fuel_data["Retail Price"] = pd.to_numeric(fuel_data["Retail Price"], errors="coerce")

# Remove invalid rows
fuel_data = fuel_data.dropna(subset=["Retail Price"])


# Constants
MAX_RANGE_MILES = 500
MPG = 10


def optimize_fuel_stops(total_route_miles):
    """
    Optimize fuel stops using cheapest stations
    """

    fuel_stops = []

    # Number of required stops
    number_of_stops = math.floor(total_route_miles / MAX_RANGE_MILES)

    # Get cheapest stations
    cheapest_stations = fuel_data.sort_values(by="Retail Price").head(
        number_of_stops + 1
    )

    total_cost = 0

    for _, station in cheapest_stations.iterrows():

        gallons_needed = MAX_RANGE_MILES / MPG

        stop_cost = gallons_needed * station["Retail Price"]

        total_cost += stop_cost

        fuel_stops.append(
            {
                "truckstop_name": station["Truckstop Name"],
                "city": station["City"],
                "state": station["State"],
                "fuel_price_per_gallon": round(station["Retail Price"], 2),
                "gallons_purchased": round(gallons_needed, 2),
                "stop_cost": round(stop_cost, 2),
            }
        )

    # Remaining distance fuel cost
    remaining_distance = total_route_miles % MAX_RANGE_MILES

    if remaining_distance > 0:

        average_price = fuel_data["Retail Price"].mean()

        gallons_needed = remaining_distance / MPG

        remaining_cost = gallons_needed * average_price

        total_cost += remaining_cost

    return {"fuel_stops": fuel_stops, "total_estimated_cost": round(total_cost, 2)}
