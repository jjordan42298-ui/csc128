import streamlit as st
st.title("It works")
st.write("If you can read this, Streamlit is installed correctly.")
name = st.text_input("What is your name?")
if name:
    st.write("Hello,", name)
