Python 3.14.6 (tags/v3.14.6:c63aec6, Jun 10 2026, 10:26:10) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> import sqlite3
... import streamlit as st
... from datetime import datetime
... 
... # 1. Database Setup
... def init_db():
...     conn = sqlite3.connect('hospital_booking.db')
...     c = conn.cursor()
...     # Create tables if they don't exist
...     c.execute('''CREATE TABLE IF NOT EXISTS appointments 
...                  (id INTEGER PRIMARY KEY AUTOINCREMENT, 
...                   patient_name TEXT, 
...                   doctor_name TEXT, 
...                   app_date TEXT, 
...                   app_time TEXT)''')
...     conn.commit()
...     conn.close()
... 
... # 2. Check if the slot is already taken
... def is_slot_taken(doctor, date, time):
...     conn = sqlite3.connect('hospital_booking.db')
...     c = conn.cursor()
...     c.execute("SELECT * FROM appointments WHERE doctor_name=? AND app_date=? AND app_time=?", (doctor, str(date), time))
...     result = c.fetchone()
...     conn.close()
...     return result is not None
... 
... # 3. Save the booking
... def book_appointment(patient, doctor, date, time):
...     conn = sqlite3.connect('hospital_booking.db')
...     c = conn.cursor()
...     c.execute("INSERT INTO appointments (patient_name, doctor_name, app_date, app_time) VALUES (?, ?, ?, ?)",
...               (patient, doctor, str(date), time))
...     conn.commit()
...     conn.close()
... 
... # --- App Interface ---
... init_db()
... st.title("🏥 Hospital Appointment Booking System")
... 
... st.header("Book an Appointment")
... patient_name = st.text_input("Enter Patient Name:")
doctor_name = st.selectbox("Select Doctor:", ["Dr. Smith (General)", "Dr. Jones (Pediatrics)", "Dr. Lee (Cardiology)"])

# Date and Time Selection
booking_date = st.date_input("Choose Date:", min_value=datetime.today())
booking_time = st.selectbox("Choose Time Slot:", ["09:00 AM", "10:00 AM", "11:00 AM", "02:00 PM", "03:00 PM"])

if st.button("Confirm Booking"):
    if patient_name.strip() == "":
        st.error("Please enter a patient name.")
    else:
        # Check the "Booking Tech" logic
        if is_slot_taken(doctor_name, booking_date, booking_time):
            st.error(f"Sorry, {doctor_name} is already booked at {booking_time} on this day. Please try another time!")
        else:
            book_appointment(patient_name, doctor_name, booking_date, booking_time)
            st.success(f"Success! Appointment confirmed for {patient_name} with {doctor_name} on {booking_date} at {booking_time}.")

# --- Admin View for Hospital Staff ---
st.write("---")
st.header("👨‍⚕️ View Scheduled Appointments")
if st.button("Refresh Schedule"):
    conn = sqlite3.connect('hospital_booking.db')
    c = conn.cursor()
    c.execute("SELECT * FROM appointments")
    data = c.fetchall()
    conn.close()
    
    if data:
        for row in data:
            st.write(f"**ID {row[0]}:** Patient: {row[1]} | Doctor: {row[2]} | Date: {row[3]} | Time: {row[4]}")
    else:
