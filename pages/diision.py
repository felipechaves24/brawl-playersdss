import streamlit as st 

st.header("DIVI~SÃO")
st.text("uma fucking calculadora(para divisões) man, tava expectando o que aqui?")

num1 = st.number_input(label="DIGITE um numero(n vale pi)")
num2 = st.number_input(label="DIGITE um numero(denovo)(n vale pi)")

butao_somar_clicked = st.button("dividir")

if butao_somar_clicked : 
    st.text(num1 / num2)