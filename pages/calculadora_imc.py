import streamlit as st

st.title("Calculadora IMC")

def calculador_imc():
    st.title("Calculadora de IMC")

    peso = st.number_input("Informe seu peso (kg):", min_value=20.0, max_value=300.0, step=0.5)
    altura = st.number_input("Informe sua altura (m):", min_value=0.5, max_value=2.5, step=0.01)

    if st.button("Calcular IMC"):
        if altura > 0:
            imc = peso / (altura ** 2)
            st.write(f"Seu IMC é: **{imc:.2f}**")

            if imc <= 18.5:
                st.warning("Abaixo do peso, está ok.")
            elif imc <= 24.9:
                st.success("Peso normal, está tudo ok.")
            elif imc <= 29.9:
                st.warning("Sobrepeso, porém cuidado com a saúde.")
            elif imc <= 34.9:
                st.error("Obeso.")
            elif imc <= 39.9:
                st.error("Imenso.")
            else:
                st.error("Stretched.")
        else:
            st.error("Achei não")

calculador_imc()
