from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.route_service import get_route
from .services.fuel_optimizer import optimize_fuel_stops


@api_view(["POST"])
def fuel_route(request):

    start = request.data.get("start")
    end = request.data.get("end")

    if not start or not end:
        return Response({"error": "Start and end required"}, status=400)

    route_data = get_route(start, end)

    try:
        route = route_data["routes"][0]

        distance_meters = route["summary"]["distance"]

        distance_miles = distance_meters * 0.000621371

        geometry = route["geometry"]

        coordinates = route["segments"][0]["steps"]

    except Exception as e:
        return Response({"error": str(e), "route_response": route_data})


from rest_framework.decorators import api_view
from rest_framework.response import Response

from .services.route_service import get_route
from .services.fuel_optimizer import optimize_fuel_stops


@api_view(["POST"])
def fuel_route(request):

    start = request.data.get("start")
    end = request.data.get("end")

    if not start or not end:
        return Response({"error": "Start and end required"}, status=400)

    route_data = get_route(start, end)

    try:

        route = route_data["routes"][0]

        distance_meters = route["summary"]["distance"]

        distance_miles = distance_meters * 0.000621371

    except Exception as e:

        return Response({"error": str(e), "route_response": route_data})

    optimization = optimize_fuel_stops(distance_miles)

    return Response(
        {
            "start": start,
            "end": end,
            "distance_miles": round(distance_miles, 2),
            "fuel_stops": optimization["fuel_stops"],
            "total_estimated_cost": optimization["total_estimated_cost"],
        }
    )
    optimization = optimize_fuel_stops(distance_miles)
    return Response(
        {
            "start": start,
            "end": end,
            "distance_miles": round(distance_miles, 2),
            "fuel_stops": optimization["fuel_stops"],
            "total_estimated_cost": optimization["total_estimated_cost"],
            "route_geometry": geometry,
        }
    )
