import streamlit as st

st.set_page_config(
    page_title="Gharghuti & Fit Meals",
    page_icon="🍱",
    layout="wide"
)

st.title("🍱 Gharghuti & Fit Meals")
st.subheader("Healthy Food, Homemade Taste!")

st.write(
    "Welcome to our Online Food Delivery Portal!"
)

menu = st.sidebar.selectbox(
    "Select Category",
    ["Home", "Homemade Food", "Diet Food",
     "Fitness Food", "My Cart"]
)

if menu == "Home":
    st.image(
        "https://images.unsplash.com/photo-1546069901-ba9599a7e63c",
        use_container_width=True
    )
    st.header("Welcome!")
    st.write("Enjoy fresh, healthy and homemade food.")

elif menu == "Homemade Food":
    st.header("🏠 Homemade Food")
    st.write("1. Chapati Bhaji - ₹60")
    st.write("2. Dal Rice - ₹70")
    st.write("3. Homemade Thali - ₹100")

elif menu == "Diet Food":
    st.header("🥗 Healthy Food")
    st.write("1. Fresh Fruit Salad - ₹80")
    st.write("2. Vegetable Salad - ₹70")
    st.write("3. Healthy Breakfast - ₹90")

elif menu == "Fitness Food":
    st.header("💪 Fitness Food")
    st.write("1. Sprouts Salad - ₹60")
    st.write("2. Protein-Rich Meal - ₹120")
    st.write("3. Healthy Meal Combo - ₹150")

elif menu == "My Cart":
    st.header("🛒 My Cart")
    st.info("Your cart is currently empty.")

st.sidebar.markdown("---")
st.sidebar.write("© 2026 Gharghuti & Fit Meals")
