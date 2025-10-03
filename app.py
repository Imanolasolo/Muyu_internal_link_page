# Muyu´s internal link page
import streamlit as st

# page configuration
st.set_page_config(page_title="Muyu Internal Links", page_icon="🔗", layout="wide")

col1, col2, col3 = st.columns([1, 3, 1])
with col1:
    st.image("muyu_logo_1.png", width=200)
with col2:
    st.title("Internal Link Page")
    st.markdown("""
    Bienvenido a la página de enlaces internos de Muyu. 
    
    Aquí encontrarás acceso rápido a las herramientas y recursos que utilizamos diariamente.
    """)

st.markdown("### Enlaces Rápidos")
col1, col2 = st.columns([1, 4])
with col1:
    st.page_link("https://muyucrm.streamlit.app/", label="Muyu CRM")
with col2:
    st.write(":red[Muyu CRM es nuestra herramienta principal para gestionar relaciones con clientes y ventas.]")
col1, col2 = st.columns([1, 4])
with col1:
    st.page_link("https://muyu-demo-manager.streamlit.app/", label="Muyu Demo Manager")   
with col2:
    st.write(":red[Muyu demo manager es la herramienta que utilizamos para gestionar los planes demo con las instituciones educativas.]")
with col1:
    st.page_link("https://muyulab-platform.streamlit.app/", label="Muyu Lab Platform")   
with col2:
    st.write(":red[Muyu Lab Platform es nuestra plataforma para gestionar el desarrollo y la colaboración en proyectos de investigación y programa MuyuLab.]")
with col1:
    st.page_link("https://second-version-beyond.streamlit.app/", label="Beyond platform")   
with col2:
    st.write(":red[Beyond platform es una plataforma para presentacion de videos, podcasts y eventos de la experiencia Beyond]")

