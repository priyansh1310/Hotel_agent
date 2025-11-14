import streamlit as st
import google.generativeai as genai
from hotels import get_nearest_hotels, get_hotel_details
from utils import auto_allocate_rooms, book_hotel

# Gemini API
genai.configure(api_key="YOUR_API_KEY_HERE")  # <--- Replace this


# --------------------- STREAMLIT UI ---------------------
st.set_page_config(page_title="Hotel Booking AI", page_icon="🏨")

st.title("🏨 Hotel Booking AI Agent")
st.write("Welcome! Book your hotel in a few easy steps.")


# --------------------- Step 1: Select City ---------------------
city = st.selectbox("Select Your City", ["Mumbai", "Delhi"])

if st.button("Search Hotels"):
    st.session_state.hotels = get_nearest_hotels(city)

# Display 4 nearest hotels
if "hotels" in st.session_state:
    st.subheader("Top 4 Nearest Hotels")
    for h in st.session_state.hotels:
        st.write(f"### {h['name']}")
        st.write(f"Distance: {h['distance']} km")
        st.write(f"Price: ₹{h['price']}")
        st.write(f"Rating: ⭐ {h['rating']}")
        st.write("---")

    # Step 2: Select hotel
    hotel_ids = [h["id"] for h in st.session_state.hotels]
    selected_id = st.selectbox("Select Hotel by ID", hotel_ids)

    hotel = get_hotel_details(selected_id)

    st.subheader("Hotel Details")
    st.json(hotel)

    # Step 3: Booking confirmation
    book_now = st.checkbox("Do you want to book this hotel?")

    if book_now:

        # Number of members
        members = st.number_input("Number of Members", min_value=1, step=1)

        # Auto calculate rooms
        min_rooms = auto_allocate_rooms(members)
        st.info(f"Minimum Rooms Required: {min_rooms}")

        # Ask user for rooms
        rooms = st.number_input("How many rooms do you want?", min_value=1, step=1)

        # Auto-correct if too low
        if rooms < min_rooms:
            st.warning(f"Rooms increased automatically from {rooms} to {min_rooms}")
            rooms = min_rooms

        # Number of nights
        nights = st.number_input("Number of Nights", min_value=1, step=1)

        name = st.text_input("Enter Your Name")

        if st.button("Confirm Booking"):

            receipt = book_hotel(hotel, name, members, rooms, nights)

            st.success("🎉 Booking Confirmed Successfully!")

            st.subheader("📄 Booking Summary")
            st.write(f"**Name:** {receipt['user']}")
            st.write(f"**Hotel:** {receipt['hotel_name']}")
            st.write(f"**Members:** {receipt['members']}")
            st.write(f"**Rooms:** {receipt['rooms']}")
            st.write(f"**Nights:** {receipt['nights']}")
            st.write(f"**Price per Room:** ₹{receipt['price_per_room']}")
            st.write(f"### 💰 Total Amount: ₹{receipt['total_price']}")
            st.write("Check-in: **12:00 PM** | Checkout: **11:00 AM**")
