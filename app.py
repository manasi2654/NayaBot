import streamlit as st
from auth.auth_manager import register_user, login_user
from auth.session_manager import init_session
from chatbot.bot import get_response
from chatbot.translator import translate_answer
from ui.user_dashboard import user_dashboard
from ui.admin_dashboard import admin_dashboard

st.set_page_config(page_title="NyayaBot", layout="wide")
# Add this below st.set_page_config(...)
st.sidebar.title("NyayaBot Settings")
selected_language = st.sidebar.selectbox(
    "Choose Response Language",
    ["English", "Assamese", "Bengali", "Gujarati", "Hindi", "Kannada", 
     "Malayalam", "Marathi", "Nepali", "Odia", "Punjabi", 
     "Sindhi", "Tamil", "Telugu", "Urdu"]
)


init_session()

if st.session_state.user is None:
    menu = ["Login", "Register"]
    choice = st.sidebar.selectbox("Menu", menu)

    if choice == "Register":
        new_user = st.text_input("Username")
        new_pass = st.text_input("Password", type="password")
        if st.button("Register"):
            if register_user(new_user, new_pass):
                st.success("Registered successfully! Please login.")
            else:
                st.error("Username already exists.")

    elif choice == "Login":
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        if st.button("Login"):
            user = login_user(username, password)
            if user:
                st.session_state.user = user
                st.rerun()
            else:
                st.error("Invalid login")

else:
    user = st.session_state.user
    st.sidebar.write(f"Welcome, {user['username']} ({user['role']})")
    if st.sidebar.button("Logout"):
        st.session_state.user = None
        st.rerun()

    if user["role"] == "user":
        st.header("NyayaBot - Legal Chatbot")
        input_prompt = st.chat_input("Enter your query")
        if input_prompt:
            with st.chat_message("user"):
                st.markdown(input_prompt)
            with st.chat_message("assistant"):
                response = get_response(user["username"], input_prompt)
                translated = translate_answer(response, selected_language)
                st.markdown(translated)

        user_dashboard(user["username"])

    elif user["role"] == "admin":
        st.header("Admin Panel")
        admin_dashboard()