import streamlit as st
from auth.login import login
from interface.pages.dashboard import dashboard

st.set_page_config(
    page_title="SGEA - Escola Mario Covas",
    layout="wide"
)

if "logado" not in st.session_state:
    st.session_state.logado = False

if st.session_state.logado:
    dashboard()
else:
    login()