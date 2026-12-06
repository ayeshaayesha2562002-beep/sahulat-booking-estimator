import streamlit as st
import json
import os

FILE_NAME = "sahulat_bookings.json"

# Purana data load karne ka function
def load_bookings():
    if not os.path.exists(FILE_NAME):
        return []
    try:
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    except Exception:
        return []

# Data save karne ka function
def save_bookings(bookings):
    with open(FILE_NAME, "w") as file:
        json.dump(bookings, file, indent=4)

# --- UI DESIGN SHURU ---
st.set_page_config(page_title="Sahulat Booking Estimator", page_icon="🛠️")

st.title("🛠️ Sahulat Booking Cost Estimator")
st.write("Apni service select karein aur foran PKR mein bill estimate karein.")

bookings = load_bookings()

# 1. Nayi Booking ka Form
st.subheader("Nayi Booking Add Karein")

with st.form("booking_form", clear_on_submit=True):
    customer = st.text_input("Customer ka Naam")
    
    service = st.selectbox(
        "Service Select Karein",
        ["Electrician (1000 PKR/hr)", "Plumber (800 PKR/hr)", "AC Repair (1500 PKR/hr)"]
    )
    
    hours = st.number_input("Kitne Ghante (Hours) Kaam Hai?", min_value=0.5, max_value=24.0, value=1.0, step=0.5)
    
    late_cancel = st.checkbox("Late Cancellation Fee Shamil Karein (20% Extra)")
    
    submitted = st.form_submit_button("Calculate & Save Booking")

    if submitted:
        if not customer.strip():
            st.error("Error: Meherbani karke Customer ka naam likhein!")
        else:
            # Rate nikalna
            if "Electrician" in service:
                rate = 1000
                service_name = "Electrician"
            elif "Plumber" in service:
                rate = 800
                service_name = "Plumber"
            else:
                rate = 1500
                service_name = "AC Repair"

            base_cost = rate * hours
            fee = base_cost * 0.20 if late_cancel else 0
            total_cost = base_cost + fee
            status = "Late Cancelled (20% Fee)" if late_cancel else "Confirmed"

            new_record = {
                "Customer": customer.strip(),
                "Service": service_name,
                "Hours": hours,
                "Status": status,
                "Total (PKR)": total_cost
            }

            bookings.append(new_record)
            save_bookings(bookings)
            st.success(f"Booking Save Ho Gayi! Total Bill: {total_cost} PKR")

# 2. Purani Bookings ka Table
st.divider()
st.subheader("📋 Tamam Saved Bookings")

if bookings:
    st.table(bookings)
else:
    st.info("Abhi tak koi booking save nahi hai.")