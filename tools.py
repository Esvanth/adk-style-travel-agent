from data import DESTINATIONS, ACTIVITIES, BUDGETS

def recommend_destination(travel_type: str):
    return DESTINATIONS.get(travel_type.lower(), [])

def estimate_budget(level: str):
    return BUDGETS.get(level.lower(), "Unknown")

def get_activities(place: str):
    return ACTIVITIES.get(place, [])
