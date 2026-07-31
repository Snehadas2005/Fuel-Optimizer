from rest_framework.views import APIView
from rest_framework.response import Response
import requests
from django.conf import settings
from .utils import calculate_fuel_stops

class RouteFuelOptimizer(APIView):
    def post(self, request):
        start = request.data.get("start")
        end = request.data.get("end")

        url = "https://api.openrouteservice.org/v2/directions/driving-car"
        headers = {"Authorization": settings.ORS_API_KEY}
        payload = {"coordinates": [start, end]}
        route = requests.post(url, json=payload, headers=headers).json()

        # Handle errors gracefully
        if "routes" not in route:
            return Response({"error": "Route API failed", "details": route}, status=400)

        # Extract segments from the new response format
        route_coords = [
            {"distance": seg['distance'], "stations": []}
            for seg in route['routes'][0]['segments']
        ]

        stops, total_cost = calculate_fuel_stops(route_coords)

        return Response({
            "route": route,
            "fuel_stops": stops,
            "total_cost": total_cost
        })
