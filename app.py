import streamlit as st

col_logo, col_search = st.columns([1, 7])
with col_logo:
    st.image("https://sdmntprwestus.oaiusercontent.com/files/00000000-9eac-6230-bb57-c18edcf77bcd/raw?se=2025-09-08T19%3A49%3A31Z&sp=r&sv=2024-08-04&sr=b&scid=d5d07455-34e0-5721-b110-436ba5054b67&skoid=c156db82-7a33-468f-9cdd-06af263ceec8&sktid=a48cca56-e6da-484e-a814-9c849652bcb3&skt=2025-09-08T18%3A42%3A54Z&ske=2025-09-09T18%3A42%3A54Z&sks=b&skv=2024-08-04&sig=DmULfLiE%2Bi6uMwDv%2B6GAN2WHDjMhT4QzpEZ4r%2BJt2aY%3D", width=1000)
with col_search:
    query = st.text_input("", placeholder="Digite a peça desejada...", label_visibility="collapsed")

with st.sidebar:
    botao_imc = st.button("Calculadora de IMC")

if botao_imc:
    st.switch_page("pages\calculadora_imc.py")

st.title("Mecânicas Jorge.")
st.caption("Ferramentas em Geral.")