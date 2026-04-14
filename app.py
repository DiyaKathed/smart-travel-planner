import streamlit as st
from geopy.geocoders import Nominatim
from geopy.distance import geodesic

# ---------------- DATA ---------------- #
Transport = {'Car': 15, 'Bus': 6, 'Train': 1, 'Airline': 100}
Food = {'Breakfast': 50, 'Lunch': 75, 'Dinner': 100}
stay = {'Normal': 500, 'Premium': 750, 'Luxury': 1000}

CITY_DATA = {
    "mumbai": {
        "places_to_visit": ["Gateway of India", "Marine Drive", "Elephanta Caves", "Siddhivinayak Temple"],
        "shopping_malls": ["Phoenix Marketcity", "R City Mall", "Inorbit Mall", "Oberoi Mall"],
        "movie_theaters": ["Eros Cinema", "Maratha Mandir", "PVR", "INOX"],
        "Hotels": ["The Taj Mahal Palace", "The Oberoi Mumbai", "The Westin Mumbai Powai Lake", "ITC Grand Central"]
    },
    "delhi": {
        "places_to_visit": ["India Gate", "Red Fort", "Qutub Minar", "Lotus Temple"],
        "shopping_malls": ["Select Citywalk", "DLF Promenade", "Ambience Mall", "Pacific Mall"],
        "movie_theaters": ["PVR", "INOX", "Cinepolis", "Carnival Cinemas"],
        "Hotels": ["The Imperial New Delhi", "Taj Palace", "The Lodhi", "The Leela Palace"]
    },
    "bangalore": {
        "places_to_visit": ["Lalbagh Botanical Garden", "Cubbon Park", "Bangalore Palace", "ISKCON Temple"],
        "shopping_malls": ["Orion Mall", "Phoenix Marketcity", "Forum Mall", "UB City"],
        "movie_theaters": ["Mukunda Theatre", "Srinivasa Theatre", "Urvashi Theatre"],
        "Hotels": ["Taj West End", "The Ritz-Carlton", "Shangri-La Bengaluru", "Radisson Blu Atria Bengaluru"]
    },
    "pune": {
        "places_to_visit": ["Shaniwar Wada", "Aga Khan Palace", "Sinhagad Fort", "Pataleshwar Cave Temple"],
        "shopping_malls": ["Phoenix Marketcity", "Amanora Mall", "Seasons Mall", "SGS Mall"],
        "movie_theaters": ["City Pride Multiplex", "Cinepolis", "Carnival Cinemas"],
        "Hotels": ["JW Marriott Pune", "Hyatt Pune", "Conrad Pune", "The Westin Pune Koregaon Park"]
    }
}

# ---------------- FUNCTIONS ---------------- #

def calculate_distance(city1, city2):
    geolocator = Nominatim(user_agent="travel_app")
    try:
        loc1 = geolocator.geocode(city1)
        loc2 = geolocator.geocode(city2)
        if loc1 and loc2:
            return geodesic((loc1.latitude, loc1.longitude),
                             (loc2.latitude, loc2.longitude)).km
    except:
        return None

def calculate_costs(distance, transport, food_plan, stay_type, days, people, rooms):
    if transport == "Car":
        travel = 2 * Transport[transport] * distance
    else:
        travel = 2 * Transport[transport] * distance * people

    food_cost = Food[food_plan] * days * people
    stay_cost = stay[stay_type] * days * rooms

    return travel, food_cost, stay_cost

# ---------------- UI ---------------- #

st.set_page_config(page_title="Smart Travel Planner", layout="centered")

st.title("✈️ Smart Travel Planner")
st.write("Plan your trip with cost estimation & recommendations")

# INPUTS
city1 = st.text_input("Enter your current city")
city2 = st.selectbox("Select destination city", list(CITY_DATA.keys()))

days = st.number_input("Days", min_value=1, value=2)
people = st.number_input("People", min_value=1, value=1)
rooms = st.number_input("Rooms", min_value=1, value=1)

transport = st.selectbox("Transport Mode", list(Transport.keys()))
food_plan = st.selectbox("Food Plan", list(Food.keys()))
stay_type = st.selectbox("Stay Type", list(stay.keys()))

budget = st.number_input("Your Budget (₹)", min_value=1000)

# BUTTON
if st.button("Plan My Trip 🚀"):

    distance = calculate_distance(city1, city2)

    if distance is None:
        st.error("❌ Could not calculate distance. Try valid city names.")
    else:
        st.success(f"Distance: {distance:.2f} km")

        travel, food, hotel = calculate_costs(distance, transport, food_plan, stay_type, days, people, rooms)
        total = travel + food + hotel

        st.subheader("💰 Cost Breakdown")
        st.write(f"Travel: ₹{travel:.2f}")
        st.write(f"Food: ₹{food:.2f}")
        st.write(f"Stay: ₹{hotel:.2f}")
        st.write(f"### Total: ₹{total:.2f}")

        if total > budget:
            st.warning("⚠️ Budget exceeded!")
        else:
            st.success("✅ Within budget!")

        # SHOW PLACES
        st.subheader("📍 Places to Visit")
        for place in CITY_DATA[city2]["places_to_visit"]:
            st.write("•", place)

        st.subheader("🏨 Recommended Hotels")
        for hotel in CITY_DATA[city2]["Hotels"]:
            st.write("•", hotel)

        # RATING
        rating = st.slider("Rate this planner", 1, 5)
        st.write(f"⭐ You rated: {rating}/5")