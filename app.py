import streamlit as st
from ai_service import ask_ai
from database import save_chat

# ---------------------------
# PAGE CONFIG
# ---------------------------
st.set_page_config(
    page_title="AI Travel Concierge",
    page_icon="🌍",
    layout="wide"
)

# ---------------------------
# CUSTOM CSS
# ---------------------------
st.markdown("""
<style>

.main {
    background-color: #f5f7fb;
}

h1 {
    text-align: center;
    color: #0077b6;
}

.travel-card {
    padding: 15px;
    border-radius: 12px;
    background-color: #e3f2fd;
    margin-top: 10px;
}

.stButton > button {
    width: 100%;
    background-color: #0077b6;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    border: none;
    padding: 10px;
}

.stDownloadButton > button {
    width: 100%;
    border-radius: 10px;
}

</style>
""", unsafe_allow_html=True)

# ---------------------------
# TITLE
# ---------------------------
st.markdown(
    "<h1>🌍 AI Travel Concierge</h1>",
    unsafe_allow_html=True
)

st.markdown(
    "<p style='text-align:center;'>Plan your dream trip with AI</p>",
    unsafe_allow_html=True
)

# ---------------------------
# SIDEBAR
# ---------------------------
with st.sidebar:

    st.header("✈️ Trip Preferences")

    destination = st.text_input(
        "Destination",
        placeholder="Goa"
    )

    days = st.slider(
        "Trip Duration (Days)",
        min_value=1,
        max_value=14,
        value=3
    )

    budget = st.number_input(
        "Budget (₹)",
        min_value=1000,
        max_value=1000000,
        value=15000,
        step=1000
    )

    travel_style = st.selectbox(
        "Travel Style",
        [
            "Adventure",
            "Luxury",
            "Family",
            "Solo",
            "Couple",
            "Business"
        ]
    )

# ---------------------------
# MAIN CONTENT
# ---------------------------

st.subheader("📝 Additional Requirements")

special_requirements = st.text_area(
    "",
    placeholder="Vegetarian food, beach-facing hotel, nightlife, etc..."
)

generate = st.button("🚀 Generate Travel Plan")

# ---------------------------
# GENERATE PLAN
# ---------------------------

if generate:

    if destination.strip() == "":
        st.warning("Please enter a destination.")
        st.stop()

    prompt = f"""
You are a professional travel planner.

Create a complete travel itinerary.

Destination: {destination}
Trip Duration: {days} days
Budget: ₹{budget}
Travel Style: {travel_style}

Special Requirements:
{special_requirements}

Provide:

1. Trip Overview
2. Day-by-Day Itinerary
3. Estimated Budget Breakdown
4. Recommended Food Places
5. Best Attractions
6. Travel Tips
7. Packing Suggestions

Format everything clearly using headings and bullet points.
"""

    with st.spinner("Creating your travel plan..."):

        try:

            response = ask_ai(prompt)

            save_chat(
                prompt,
                response
            )

            st.success("Travel Plan Generated Successfully!")

            st.markdown("## 📍 Your Travel Plan")

            st.write(response)

            st.download_button(
                label="📄 Download Itinerary",
                data=response,
                file_name=f"{destination}_itinerary.txt",
                mime="text/plain"
            )

        except Exception as e:

            st.error(
                f"Error: {str(e)}"
            )

# ---------------------------
# FOOTER INFO
# ---------------------------

st.divider()

col1, col2, col3 = st.columns(3)

with col1:
    st.info("🗺️ Personalized Itineraries")

with col2:
    st.info("💰 Budget Planning")

with col3:
    st.info("✈️ Smart Travel Suggestions")