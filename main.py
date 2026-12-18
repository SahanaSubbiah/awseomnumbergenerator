import random
import streamlit as st

st.title("The Awesome Number Generator")

if st.button("Generate a number"):
    st.header(random.randint(1, 10))
