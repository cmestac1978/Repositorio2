import streamlit as st
import Funciones as fun
st.title("Aplicación de funciones")
capital = st.number_input("Ingrese capital" , 100,10000 , value = 130) 
tiempo = st.number_input("Ingrese Tiempo ," , value=12)
tasa = st.number_input("Ingrese Tasa" , value = 0.05)  

interes = fun.interes_simple(capital_inicial=capital, tiempo_meses = tiempo)
st.write("Interes es : " , int(interes))