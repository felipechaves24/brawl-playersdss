import streamlit as st 

st.header("pags principal(só isso)")

st.page_link("pages/add.py", label="Somar", icon="➕")
st.page_link("pages/minus.py", label="Subtrair", icon="➖")
st.page_link("pages/times.py", label="Multiplicar", icon="✖")
st.page_link("pages/diision.py", label="Dividir", icon="➗")
