# app.py — Home & navegación
import streamlit as st
from core.db import init_db, list_leads

st.set_page_config(page_title="Agente Comercial Babel PRO", layout="wide", page_icon="🧭")
init_db()

st.title("Agente Comercial Babel — Vista Profesional")
st.caption("Lead → Calificación → Caso de Negocio → Solución (multi-agente + RAG) → PDF")

leads = list_leads(limit=5)
c1, c2, c3, c4 = st.columns(4)
c1.metric("Leads recientes", len(leads))
c2.metric("Memoria persistente", "Sí")
c3.metric("Multiagentes", "Activo")
c4.metric("RAG competidores", "Disponible")

st.sidebar.title("Navegación")
st.sidebar.page_link("pages/1_Lead.py", label="1) Lead")
st.sidebar.page_link("pages/2_Calificacion.py", label="2) Calificación")
st.sidebar.page_link("pages/3_CasoNegocio.py", label="3) Caso de Negocio")
st.sidebar.page_link("pages/4_Solucion.py", label="4) Solución (Multiagente + RAG)")

st.markdown("""
### ¿Qué ofrece esta versión PRO?
- **Memoria persistente (SQLite)** de leads, evaluaciones, casos y propuestas
- **Multiagentes** (negocio, técnico, competitivo, redactor) con orquestación
- **RAG** contra índice persistente de Babel y competidores
- **PDF** ejecutivo con acentos/ñ (DejaVu)
""")
