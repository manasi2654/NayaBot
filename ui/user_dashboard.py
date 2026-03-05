import streamlit as st
from config.db import history_col

def user_dashboard(username):
    st.subheader("Your Search History")
    history = list(history_col.find({"username": username}).sort("timestamp", -1))
    for h in history:
        st.write(f"❓ {h['query']} \n\n 💬 {h['response']} \n\n 🕒 {h['timestamp']}")
