# Agente Comercial Babel PRO (Streamlit)
Fases: Lead → Calificación → Caso de Negocio → Solución (Multiagentes + RAG) → PDF

## Run
pip install -r requirements.txt
export OPENAI_API_KEY=sk-...
streamlit run app.py

## Estructura
- core/db.py — SQLite con SQLAlchemy (memoria persistente)
- core/agents.py — Multiagentes (negocio, técnico, competitivo, redactor)
- core/rag.py — RAG persistente (data/rag_index.json)
- core/pdf.py — PDF con DejaVu
- pages/ — 4 hojas
- scripts/seed_rag.py — Semilla de RAG
- data/rag_index.json — Índice (vacío al inicio)
