import streamlit as st
from config.db import history_col

def admin_dashboard():
    st.subheader("Admin Dashboard - User Activity")
    history = list(history_col.find().sort("timestamp", -1))
    for h in history:
        st.write(f"👤 {h['username']} | ❓ {h['query']} | 💬 {h['response']} | 🕒 {h['timestamp']}")
