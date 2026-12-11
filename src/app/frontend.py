import json
import time
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).resolve().parents[2]
STATUS_PATH = BASE_DIR / "src" / "data" / "status.json"

st.set_page_config(page_title="Dashboard Automatizado", layout="wide")

header_html = ""
header_html += "<div style='text-align:center;padding:1.5rem 1rem 0.5rem 1rem;'>"
header_html += "<h1 style='margin:0;font-size:2.2rem;'>🤖 Bot Process Automation</h1>"
header_html += "<p style='margin:0.4rem 0 0 0;opacity:0.75;'>Acompanhamento em tempo real do cadastro de produtos</p>"
header_html += "</div>"
st.markdown(header_html, unsafe_allow_html=True)
st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)

def load_status():
  if not STATUS_PATH.exists(): return None
  return json.loads(STATUS_PATH.read_text(encoding="utf-8"))

status = load_status()

if status is None:
  st.info("Bot ainda nao Iniciado.")
  st.stop()

total = int(status.get("total", 0) or 0)
done = int(status.get("cadastrados", 0) or 0)
fails = int(status.get("falhas", 0) or 0)
progress = (done + fails) / total if total else 0

card_html = ""
card_html += "<div style='background:rgba(255,255,255,0.06);border:1px solid rgba(255,255,255,0.12);border-radius:20px;padding:1.5rem;'>"
card_html += f"<p style='margin:0;opacity:0.75;'>Status: <b>{status.get('status', '-')}</b> | Inicio: {status.get('inicio', '-')} | Ultima atualizacao: {status.get('ultima_atualizacao', '-')}</p>"
card_html += f"<h3 style='margin:0.8rem 0 0 0;'>Produto atual: {status.get('atual', '-')}</h3>"
card_html += f"<p style='margin:0.4rem 0 0 0;opacity:0.85;'>Ultimo erro: {status.get('ultimo_erro', '-')}</p>"
card_html += "</div>"
st.markdown(card_html, unsafe_allow_html=True)
st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)
col1.metric("Total", total)
col2.metric("Cadastrados", done)
col3.metric("Falhas", fails)
col4.metric("Progresso", f"{int(progress * 100)}%")
st.progress(progress)
st.markdown("<div style='height:1.5rem;'></div>", unsafe_allow_html=True)

st.subheader("Falhas")
fails_list = status.get("falhas_lista", [])
if fails_list: st.dataframe(fails_list, use_container_width=True)
else: st.success("Nenhuma falha ate agora.")
auto = st.checkbox("Atualizar Automaticamente", value=True)
if auto:
  time.sleep(2)
  st.rerun()
