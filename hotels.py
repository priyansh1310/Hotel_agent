# ---- Hotel Data ----
hotels = [
    {"id": 1, "name": "Hotel Sunrise", "city": "Mumbai", "distance": 1.2,
     "price": 3200, "rating": 4.3, "amenities": ["WiFi", "AC", "Breakfast"]},

    {"id": 2, "name": "Sea View Residency", "city": "Mumbai", "distance": 2.8,
     "price": 4500, "rating": 4.6, "amenities": ["Pool", "WiFi", "Sea View"]},

    {"id": 3, "name": "Budget Stay Inn", "city": "Mumbai", "distance": 0.9,
     "price": 1800, "rating": 4.0, "amenities": ["WiFi", "Parking"]},

    {"id": 4, "name": "Luxury Palace Hotel", "city": "Mumbai", "distance": 3.5,
     "price": 7200, "rating": 4.8, "amenities": ["Spa", "Gym", "Pool"]},

    {"id": 5, "name": "City Comfort Hotel", "city": "Delhi", "distance": 1.3,
     "price": 2600, "rating": 4.1, "amenities": ["AC", "WiFi"]},

    {"id": 6, "name": "Grand Delhi Resort", "city": "Delhi", "distance": 3.9,
     "price": 5800, "rating": 4.7, "amenities": ["Pool", "Gym", "Spa"]},
]


def get_nearest_hotels(city):
    matches = [h for h in hotels if h["city"].lower() == city.lower()]
    sorted_hotels = sorted(matches, key=lambda x: x["distance"])
    return sorted_hotels[:4]


def get_hotel_details(hotel_id):
    for h in hotels:
        if h["id"] == hotel_id:
            return h
    return None
