import streamlit as st 

st.title("Ola seja bemvindo ao aplicativo pratico de calculadora")

pags = (
      st.Page("pages/mainpage.py"),
      st.Page("pages/add.py"),
      st.Page("pages/minus.py"),
      st.Page("pages/times.py"),
      st.Page("pages/diision.py"),
)


  


ao = st.navigation(pags)

ao.run()