import streamlit as st

st.set_page_config(page_title="Hotel Menu", layout="centered")

# 🎨 Custom Styling
st.markdown("""
    <style>
    body {
        background-color: #0A1F3D;
    }
    .card {
        background-color: #F5E6C8;
        padding: 10px;
        border-radius: 10px;
        margin-bottom: 15px;
    }
    .header {
        background-color: orange;
        padding: 8px;
        border-radius: 8px;
        font-weight: bold;
    }
    </style>
""", unsafe_allow_html=True)

st.title("🍽️ Hotel Menu")

# 🔁 Veg / Non-Veg Toggle
menu_type = st.radio("Select Type", ["Non-Veg", "Veg"])

def show_section(title, items):
    st.markdown(f"<div class='card'>", unsafe_allow_html=True)
    st.markdown(f"<div class='header'>{title}</div>", unsafe_allow_html=True)

    for item, price in items:
        st.write(f"{item} — ₹{price}")

    st.markdown("</div>", unsafe_allow_html=True)

# 🍗 NON-VEG MENU
if menu_type == "Non-Veg":
    show_section("Mutton", [
        ("Mutton Curry", 300),
        ("Mutton Masala", 320),
        ("Mutton Fry / Dry", 300),
        ("Aalni Fry / Kharda Fry", 300),
        ("Soup", 60),
    ])

    show_section("Boiler Chicken", [
        ("Chicken Curry", 180),
        ("Chicken Masala", 200),
        ("Chicken Fry / Dry", 180),
        ("Butter Chicken Masala", 220),
    ])

    show_section("Gavran Chicken", [
        ("Gavran Chicken Curry", 230),
        ("Gavran Chicken Masala", 250),
        ("Gavran Chicken Fry", 230),
    ])

# 🥦 VEG MENU
else:
    show_section("Paneer", [
        ("Paneer Butter Masala", 180),
        ("Paneer Tikka Masala", 200),
    ])

    show_section("Veg Items", [
        ("Mix Veg", 140),
        ("Dal Fry", 120),
        ("Veg Kolhapuri", 160),
    ])

st.markdown("### GST 5% Extra")