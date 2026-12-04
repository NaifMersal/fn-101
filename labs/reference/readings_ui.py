"""Display the same calculation through a Streamlit browser interface."""

import streamlit as st

st.title("Meter readings")
first = st.number_input("First reading", min_value=0, value=7)
second = st.number_input("Second reading", min_value=0, value=20)
st.write(f"Total: {first + second} L")
