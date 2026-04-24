import streamlit as st
import random

st.set_page_config(page_title="Love Notes", page_icon="💌")

st.title("💌 Virtual Love Jar")

reasons = [
    "The way you make me laugh until I can't breathe.",
    "Your kindness towards everyone you meet.",
    "How you always know when I need a hug.",
    "The way you follow your dreams with so much passion."
]

if st.button("Draw a Note"):
    note = random.choice(reasons)
    st.info(f"✨ {note}")
  
