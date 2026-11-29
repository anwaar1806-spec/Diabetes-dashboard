import streamlit as st
import database as db

db.create_table()

st.set_page_config(page_title="Diabetes Dashboard", page_icon="🩺")
st.title("🩺 Diabetes Risk Prediction")

# Login yaad rakhne ke liye
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# Agar login nahi hai to Login / Register dikhao
if not st.session_state.logged_in:
    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Register":
        st.subheader("Create New Account")
        name = st.text_input("Full Name")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Register"):
            if db.register_user(name, email, password):
                st.success("Account ban gaya! Ab Login karo.")
            else:
                st.error("Email pehle se hai ya kuch ghalat hai.")

    elif choice == "Login":
        st.subheader("Login to Dashboard")
        email = st.text_input("Email")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            user = db.login_user(email, password)
            if user:
                st.session_state.logged_in = True
                st.session_state.user_name = user[1]
                st.rerun()
            else:
                st.error("Email ya Password ghalat hai.")

# Agar login hai to Dashboard dikhao
else:
    st.sidebar.write(f"Welcome, {st.session_state.user_name} 👋")
    if st.sidebar.button("Logout"):
        st.session_state.logged_in = False
        st.session_state.user_name = ""
        st.rerun()

    st.subheader("Check Your Risk")
    glucose = st.slider("Glucose Level", 50, 300, 120)
    bmi = st.slider("BMI", 10.0, 50.0, 25.0)

    if st.button("Check Risk"):
        if glucose > 140 or bmi > 30:
            st.error("⚠️ High Risk - Doctor se check karwao")
        elif glucose > 110:
            st.warning("🟡 Medium Risk - Diet ka khayal rakho")
        else:
            st.success("✅ Low Risk - Sab theek hai")