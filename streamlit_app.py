import streamlit as st

st.set_page_config(
    page_title="Página Principal",
    page_icon="🏠",
    layout="centered"
)

st.title("Bem-vindo ao Sistema de Observações")
st.sidebar.success("Selecione uma página acima.")

st.markdown(
    """
    Este é um sistema para clientes adicionarem observações e para
    administradores visualizarem essas informações.

    **👈 Selecione uma das páginas na barra lateral para começar:**

    - **Cliente:** Para adicionar novas observações.
    - **Administrador:** Para visualizar as observações enviadas (requer senha).
    """
)