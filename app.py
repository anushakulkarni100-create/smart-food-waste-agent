if expiry_time.date() <= date.today():
    if expiry_time.date() <= date.today():
    st.warning("Attention: Check this food immediately.")
else:
    st.success("Food has time remaining according to your estimate.")
    if expiry_time <= date.today():
    st.warning("Attention: Check this food immediately.")
else:
    st.success("Food has time remaining according to your estimate.")# smart-food-waste-agent
import streamlit as st
from datetime import date, timedelta

st.set_page_config(page_title="Smart Food Waste Agent")

st.title("🥗 Smart Food Waste Reduction Agent")
st.write("Reduce food waste and help people through food donations.")

food_name = st.text_input("Enter food name")
prepared_date = st.date_input("Preparation date", value=date.today())
shelf_life = st.number_input("Estimated storage period (hours)", min_value=1, value=24)
quantity = st.number_input("Food quantity (servings)", min_value=1, value=1)

if st.button("Analyze Food"):
    expiry_time = prepared_date + timedelta(hours=shelf_life)

    st.subheader("Food Analysis")
    st.write("Food:", food_name)
    st.write("Quantity:", quantity)
    st.write("Estimated use-by time:", expiry_time)

    if expiry_time.date() <= date.today():
        st.warning("Attention: Check this food immediately.")
    else:
        st.success("Food has time remaining according to your estimate.")

    st.info("AI estimate only. Check storage history and food safety before donation or consumption.")
