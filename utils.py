def auto_allocate_rooms(members):
    rooms = members // 4
    if members % 4 != 0:
        rooms += 1
    return rooms


def book_hotel(hotel, user_name, members, rooms, nights):
    total_price = hotel["price"] * rooms * nights
    return {
        "hotel_name": hotel["name"],
        "user": user_name,
        "members": members,
        "rooms": rooms,
        "nights": nights,
        "price_per_room": hotel["price"],
        "total_price": total_price
    }
