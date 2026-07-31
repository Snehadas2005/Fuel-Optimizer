import csv
from .models import FuelStation

def load_fuel_data(csv_file="fuel-prices-for-be-assessment.csv"):
    with open(csv_file, newline='') as f:
        reader = csv.DictReader(f)
        for row in reader:
            FuelStation.objects.create(
                name=row['station_name'],
                latitude=float(row['lat']),
                longitude=float(row['lng']),
                price=float(row['price'])
            )

def calculate_fuel_stops(route_segments):
    stops = []
    total_cost = 0

    for segment in route_segments:
        if not segment['stations']:
            continue

        cheapest = min(segment['stations'], key=lambda s: s.price)
        stops.append(cheapest)
        total_cost += cheapest.price

    return stops, total_cost
