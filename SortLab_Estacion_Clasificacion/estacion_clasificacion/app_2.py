import json
import random
import time
from pathlib import Path

import pandas as pd
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="SortLab | Estación de clasificación", page_icon="🏭", layout="wide")

ROOT = Path(__file__).parent
with open(ROOT / "dispositivos.json", "r", encoding="utf-8") as f:
    DEVICES = json.load(f)

COLORS = {"DI":"#38bdf8", "DO":"#fb923c", "AI":"#4ade80", "AO":"#c084fc", "HSC":"#f87171"}
LABELS = {"DI":"Entrada digital", "DO":"Salida digital", "AI":"Entrada analógica", "AO":"Salida analógica", "HSC":"Conteo rápido"}

if "running" not in st.session_state:
    st.session_state.running = False
if "products" not in st.session_state:
    st.session_state["products"] = []
if "counts" not in st.session_state:
    st.session_state.counts = {"Pequeño": 0, "Mediano": 0, "Grande": 0, "Metálico": 0}
if "selected" not in st.session_state:
    st.session_state.selected = "S01"
if "sequence" not in st.session_state:
    st.session_state.sequence = 0

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Mono:wght@400;500&family=Manrope:wght@400;500;600;700;800&display=swap');
html, body, [class*="css"] {font-family:'Manrope',sans-serif;}
.stApp {background:radial-gradient(circle at 10% 0%,#172b3c 0,#0b1420 40%,#080e17 100%); color:#e5edf5;}
.block-container {padding-top:1.6rem; max-width:1450px;}
h1,h2,h3 {letter-spacing:-.04em;}
.hero {background:linear-gradient(120deg,rgba(15,36,52,.98),rgba(20,48,62,.78)); border:1px solid #29465a; border-radius:22px; padding:24px 28px; margin-bottom:18px;}
.eyebrow {font:500 11px 'DM Mono'; color:#6ee7b7; letter-spacing:.18em; text-transform:uppercase;}
.hero h1 {font-size:35px; margin:7px 0 6px; color:#f8fafc;}
.hero p {color:#a9bdcc; margin:0; font-size:14px;}
.panel {background:rgba(16,29,42,.9); border:1px solid #24394b; border-radius:18px; padding:17px 18px; margin-bottom:14px;}
.panel-title {font-size:16px; font-weight:800; color:#f1f5f9; margin-bottom:5px;}
.muted {color:#91a5b6; font-size:12px;}
.metric {background:#112333; border:1px solid #284459; padding:15px; border-radius:15px;}
.metric .num {font:500 28px 'DM Mono'; color:#f8fafc;}
.metric .cap {font-size:11px; color:#9db1c2; text-transform:uppercase; letter-spacing:.08em;}
.tag {font:500 11px 'DM Mono'; border-radius:7px; padding:4px 8px; display:inline-block; margin-right:5px; background:#1e3447; color:#cde5f5;}
.device-card {background:#102334; border:1px solid #284459; border-radius:13px; padding:12px; min-height:84px;}
.device-card b {color:#f1f5f9; font-size:13px;}
.device-card small {color:#9bb0c0;}
div[data-testid="stButton"] button {border-radius:10px; border:1px solid #35536a; background:#122b3d; color:#dceaf4; font-weight:700;}
div[data-testid="stButton"] button:hover {border-color:#6ee7b7; color:#6ee7b7;}
div[data-testid="stTabs"] button {color:#a8bdcc;}
div[data-testid="stTabs"] button[aria-selected="true"] {color:#6ee7b7;}
div[data-testid="stDataFrame"] {border:1px solid #29465a; border-radius:12px; overflow:hidden;}
div[data-testid="stAlert"] {border-radius:12px;}
footer {visibility:hidden;}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
  <div class="eyebrow">Mecatrónica industrial · Proyecto integrador</div>
  <h1>SortLab <span style="color:#6ee7b7">/</span> Estación de clasificación</h1>
  <p>Explorador interactivo de sensores, actuadores y arquitectura I/O · Clasificación por tamaño y material</p>
</div>
""", unsafe_allow_html=True)

def device_by_tag(tag):
    return next((d for d in DEVICES if d["tag"] == tag), DEVICES[0])

def add_product(height, material):
    if not st.session_state.running:
        st.warning("Primero inicia la estación.")
        return
    if height < 35:
        category = "Pequeño"
    elif height < 70:
        category = "Mediano"
    else:
        category = "Grande"
    st.session_state.sequence += 1
    item = {"id": st.session_state.sequence, "height": height, "material": material, "category": category}
    st.session_state["products"].append(item)
    st.session_state.counts[category] += 1
    if material == "Metálico":
        st.session_state.counts["Metálico"] += 1

def conveyor_svg(running=True):
    motion = "beltmove 1.4s linear infinite" if running else "none"
    return f"""
    <div style="background:linear-gradient(135deg,#0e2030,#102b3a);border:1px solid #2b4b60;border-radius:18px;padding:10px;">
    <svg viewBox="0 0 1000 390" width="100%" role="img" aria-label="Diagrama de estación clasificadora">
      <defs>
        <linearGradient id="belt" x1="0" x2="0" y1="0" y2="1"><stop stop-color="#607989"/><stop offset="1" stop-color="#263c4b"/></linearGradient>
        <linearGradient id="metal" x1="0" x2="1"><stop stop-color="#9fb3c1"/><stop offset="1" stop-color="#526d7c"/></linearGradient>
        <style>
          @keyframes beltmove {{from{{stroke-dashoffset:0}}to{{stroke-dashoffset:-48}}}}
          @keyframes bob {{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
          .beltline{{stroke:#b4c7d3;stroke-width:4;stroke-dasharray:20 18;animation:{motion};}}
          .prod{{animation:bob 1.4s ease-in-out infinite;}}
          .sensor{{fill:#1d4354;stroke:#6ee7b7;stroke-width:2}}
          .label{{font:600 13px Manrope,Arial;fill:#d8e7f0}}
          .sub{{font:11px 'DM Mono',monospace;fill:#9fb5c5}}
        </style>
      </defs>
      <text x="28" y="30" class="sub">FLUJO DEL PROCESO →</text>
      <rect x="48" y="230" width="880" height="64" rx="16" fill="url(#belt)" stroke="#8ca4b3" stroke-width="2"/>
      <line x1="66" y1="261" x2="910" y2="261" class="beltline"/>
      {''.join(f'<circle cx="{x}" cy="310" r="16" fill="#243d4d" stroke="#7b94a4" stroke-width="4"/>' for x in range(90,910,100))}
      <rect x="95" y="88" width="65" height="58" rx="8" class="sensor"/>
      <path d="M127 146 L127 220" stroke="#6ee7b7" stroke-width="2" stroke-dasharray="5 5"/>
      <text x="78" y="75" class="label">S01 · FOTOELÉCTRICO</text>
      <rect x="300" y="75" width="72" height="55" rx="8" class="sensor"/>
      <path d="M336 130 L336 220" stroke="#4ade80" stroke-width="2" stroke-dasharray="5 5"/>
      <text x="270" y="61" class="label">S03 · LÁSER / ALTURA</text>
      <rect x="500" y="92" width="64" height="48" rx="8" fill="#243d4d" stroke="#f87171" stroke-width="2"/>
      <text x="480" y="78" class="label">S04 · ENCODER</text>
      <rect x="710" y="170" width="50" height="58" rx="8" fill="#233e50" stroke="#fb923c" stroke-width="2"/>
      <path d="M735 170 L735 140" stroke="#fb923c" stroke-width="3"/>
      <text x="678" y="126" class="label">Y01 · DESVÍO S</text>
      <rect x="815" y="170" width="50" height="58" rx="8" fill="#233e50" stroke="#fb923c" stroke-width="2"/>
      <path d="M840 170 L840 140" stroke="#fb923c" stroke-width="3"/>
      <text x="785" y="126" class="label">Y02 / Y03</text>
      <g class="prod">
        <rect x="190" y="205" width="42" height="25" rx="4" fill="#60a5fa" stroke="#bfdbfe"/>
        <rect x="405" y="185" width="50" height="45" rx="4" fill="#fbbf24" stroke="#fde68a"/>
        <rect x="590" y="160" width="58" height="70" rx="4" fill="#f87171" stroke="#fecaca"/>
      </g>
      <text x="190" y="350" class="sub">CINTA TRANSPORTADORA · MOTOR M01 + VARIADOR</text>
      <rect x="50" y="360" width="12" height="12" rx="3" fill="#38bdf8"/><text x="68" y="371" class="sub">DI</text>
      <rect x="120" y="360" width="12" height="12" rx="3" fill="#4ade80"/><text x="138" y="371" class="sub">AI</text>
      <rect x="190" y="360" width="12" height="12" rx="3" fill="#f87171"/><text x="208" y="371" class="sub">HSC</text>
      <rect x="275" y="360" width="12" height="12" rx="3" fill="#fb923c"/><text x="293" y="371" class="sub">DO</text>
      <rect x="360" y="360" width="12" height="12" rx="3" fill="#c084fc"/><text x="378" y="371" class="sub">AO</text>
    </svg></div>"""

# Sidebar controls
with st.sidebar:
    st.markdown("## ⚙️ Panel de operación")
    st.caption("Simulación educativa: no existe conexión física con un PLC.")
    if st.button("▶ Iniciar estación", use_container_width=True, type="primary"):
        st.session_state.running = True
    if st.button("■ Detener estación", use_container_width=True):
        st.session_state.running = False
    st.markdown("---")
    st.markdown("### Crear producto")
    height = st.slider("Altura del producto (mm)", 10, 100, 45, 5)
    material = st.selectbox("Característica física", ["No metálico", "Metálico"])
    st.caption("Clasificación: <35 mm pequeño · 35–69 mm mediano · ≥70 mm grande.")
    if st.button("＋ Introducir producto", use_container_width=True):
        add_product(height, material)
    if st.button("↺ Reiniciar contadores", use_container_width=True):
        st.session_state["products"] = []
        st.session_state.counts = {"Pequeño":0,"Mediano":0,"Grande":0,"Metálico":0}
        st.session_state.sequence = 0

tabs = st.tabs(["🏭 Simulador", "🔌 Arquitectura I/O", "🧩 Dispositivos", "📋 Tabla I/O", "📚 Proyecto"])

with tabs[0]:
    status = "EN MARCHA" if st.session_state.running else "DETENIDA"
    color = "#6ee7b7" if st.session_state.running else "#fca5a5"
    st.markdown(f'<div class="panel"><span class="tag">ESTADO</span><b style="color:{color}">{status}</b><span class="muted" style="float:right">PLC simulado · S7-1200</span></div>', unsafe_allow_html=True)
    st.markdown(conveyor_svg(st.session_state.running), unsafe_allow_html=True)
    c1,c2,c3,c4 = st.columns(4)
    metrics = [
        ("Pequeños",st.session_state.counts["Pequeño"]),
        ("Medianos",st.session_state.counts["Mediano"]),
        ("Grandes",st.session_state.counts["Grande"]),
        ("Metálicos",st.session_state.counts["Metálico"])
    ]
    for col,(label,value) in zip([c1,c2,c3,c4],metrics):
        with col:
            st.markdown(f'<div class="metric"><div class="num">{value:03d}</div><div class="cap">{label} clasificados</div></div>',unsafe_allow_html=True)
    st.markdown("### Últimos productos procesados")
    if st.session_state["products"]:
        df = pd.DataFrame(st.session_state["products"][-8:][::-1])
        df = df.rename(columns={"id":"N.º","height":"Altura (mm)","material":"Material","category":"Categoría"})
        st.dataframe(df, use_container_width=True, hide_index=True)
    else:
        st.info("Inicia la estación y agrega un producto desde el panel lateral para comenzar la simulación.")
    st.caption("La simulación clasifica por altura ingresada. El sensor inductivo registra la presencia de material metálico como característica adicional.")

with tabs[1]:
    st.markdown("### Arquitectura funcional del sistema")
    st.markdown('<div class="muted">El flujo de información va desde los sensores de campo hacia el PLC y desde el PLC hacia las interfaces de potencia y actuadores.</div>',unsafe_allow_html=True)
    st.image("https://dummyimage.com/1x1/0b1420/0b1420.png", width=1) if False else None
    st.markdown("""
    <div class="panel">
      <div style="display:flex;gap:10px;flex-wrap:wrap;align-items:center;justify-content:center">
        <div class="device-card" style="flex:1;min-width:180px"><b>CAMPO / SENSORES</b><br><small>S01 fotoeléctrico · S02 inductivo<br>S03 láser · S04 encoder</small></div>
        <div style="font-size:24px;color:#6ee7b7">→</div>
        <div class="device-card" style="flex:1;min-width:180px;border-color:#6ee7b7"><b>PLC SIEMENS S7-1200</b><br><small>CPU 1214C · lógica de clasificación<br>HSC · memoria de proceso</small></div>
        <div style="font-size:24px;color:#6ee7b7">→</div>
        <div class="device-card" style="flex:1;min-width:180px"><b>INTERFACES / ACTUADORES</b><br><small>Válvulas · VFD · piloto LED<br>Cilindros neumáticos · motor</small></div>
      </div>
      <div style="margin-top:16px;border-top:1px solid #29465a;padding-top:12px;color:#9fb5c5;font-size:12px">Alimentación de control: 24 VDC · Circuito de potencia del motor separado del circuito de señales.</div>
    </div>""",unsafe_allow_html=True)
    st.markdown("#### Categorías de señal")
    cols = st.columns(5)
    for col,key in zip(cols,["DI","DO","AI","AO","HSC"]):
        with col:
            st.markdown(f'<div class="metric"><div style="font:600 22px DM Mono;color:{COLORS[key]}">{key}</div><div class="cap">{LABELS[key]}</div></div>',unsafe_allow_html=True)
    st.markdown("#### Controlador seleccionado")
    st.write("**Siemens SIMATIC S7-1200 – CPU 1214C DC/DC/DC** (referencia de proyecto). Dispone de 14 entradas digitales y 10 salidas digitales integradas; las señales analógicas se incorporan mediante módulos de expansión.")
    st.write("**Expansiones:** SM 1231 AI 4×13 bit para el sensor de distancia y SM 1232 AQ 2×14 bit para la referencia analógica del variador.")
    st.warning("Las direcciones se presentan como propuesta didáctica. Deben confirmarse en TIA Portal según el orden físico de módulos, versión de CPU y configuración real.")

with tabs[2]:
    st.markdown("### Explorar sensores y actuadores")
    left,right = st.columns([1,1.5],gap="large")
    with left:
        signal_filter = st.selectbox("Filtrar por tipo de señal",["Todos","DI","DO","AI","AO","HSC"])
        search = st.text_input("Buscar por TAG, nombre o modelo",placeholder="Ej. S03, encoder, DT35")
        filtered = [d for d in DEVICES if (signal_filter=="Todos" or signal_filter in d["signal"]) and search.lower() in (d["tag"]+" "+d["name"]+" "+d["model"]).lower()]
        for d in filtered:
            if st.button(f'{d["tag"]} · {d["name"]}',key="sel_"+d["tag"],use_container_width=True):
                st.session_state.selected = d["tag"]
    with right:
        d = device_by_tag(st.session_state.selected)
        signal = d["signal"].split(" + ")[0]
        st.markdown(f'<div class="panel"><span class="tag">{d["tag"]}</span><span class="tag" style="color:{COLORS.get(signal,"#fff")}">{d["signal"]}</span><h2 style="margin:12px 0 3px">{d["name"]}</h2><div class="muted">{d["brand"]} · {d["model"]}</div><hr style="border-color:#29465a"><b>Principio de funcionamiento</b><p class="muted">{d["principle"]}</p><b>Función en el proceso</b><p class="muted">{d["role"]}</p><b>Características eléctricas</b><p class="muted">{d["electrical"]}</p><b>Direccionamiento</b><p class="muted">IEC: <code>{d["address_iec"]}</code> · Siemens: <code>{d["address_plc"]}</code> · Tipo: {d["datatype"]}</p><b>Módulo / canal</b><p class="muted">{d["module"]}</p><b>Acondicionamiento</b><p class="muted">{d["conditioning"]}</p><b>Precauciones</b><p class="muted">{d["precautions"]}</p><b>Fuente técnica</b><p class="muted">{d["source"]}</p></div>',unsafe_allow_html=True)

with tabs[3]:
    st.markdown("### Asignación y direccionamiento de entradas / salidas")
    rows = []
    for d in DEVICES:
        rows.append({"TAG":d["tag"],"Dispositivo":d["name"],"Señal":d["signal"],"Rango / nivel":d["electrical"],"Dirección IEC":d["address_iec"],"Dirección Siemens":d["address_plc"],"Dato":d["datatype"],"Módulo":d["module"]})
    rows.append({"TAG":"HSC01","Dispositivo":"Valor acumulado del contador rápido","Señal":"HSC","Rango / nivel":"Valor interno DINT","Dirección IEC":"%ID1000*","Dirección Siemens":"%ID1000*","Dato":"DINT","Módulo":"Contador rápido de CPU"})
    st.dataframe(pd.DataFrame(rows),use_container_width=True,hide_index=True)
    st.caption("* Dirección ilustrativa para el valor del HSC; no es una entrada física adicional. Confirmar el mapeo real del contador en TIA Portal.")
    st.markdown("#### Leyenda de señales")
    st.markdown("🔵 DI: entrada digital · 🟠 DO: salida digital · 🟢 AI: entrada analógica · 🟣 AO: salida analógica · 🔴 HSC: conteo rápido.")
    st.download_button("⬇ Descargar tabla I/O en CSV",pd.DataFrame(rows).to_csv(index=False).encode("utf-8-sig"),"tabla_io_estacion.csv","text/csv")

with tabs[4]:
    st.markdown("### Descripción del proyecto")
    st.write("La estación automatizada transporta productos mediante una banda. Un sensor fotoeléctrico detecta la presencia, un sensor láser mide la altura, un sensor inductivo identifica material metálico y un encoder registra el desplazamiento. El PLC procesa estas señales y activa válvulas neumáticas para desviar los productos a sus respectivas categorías.")
    st.markdown("#### Secuencia de funcionamiento")
    steps = [
        "El motor y la banda transportadora se ponen en marcha mediante el variador.",
        "El sensor fotoeléctrico detecta la llegada de un producto.",
        "El sensor láser obtiene la distancia y el PLC calcula la altura con una referencia calibrada.",
        "El sensor inductivo determina si existe material metálico.",
        "El encoder permite estimar la posición del producto sobre la banda.",
        "El PLC activa el desviador correspondiente: pequeño, mediano o grande.",
        "La torreta luminosa informa el estado de la estación."
    ]
    for i,s in enumerate(steps,1):
        st.markdown(f"**{i}.** {s}")
    st.markdown("#### Criterios de clasificación de la simulación")
    st.write("Pequeño: altura menor a 35 mm. Mediano: desde 35 mm hasta menos de 70 mm. Grande: 70 mm o más. El material metálico se registra como característica adicional y no sustituye la clasificación por tamaño.")
    st.markdown("#### Seguridad y alcance")
    st.warning("Aplicación educativa. No se comunica con un PLC físico ni acciona maquinaria. Una implementación real requiere validación de hojas de datos, diseño neumático y eléctrico, protecciones, resguardos y circuito de seguridad independiente. La parada de emergencia nunca debe depender de esta web.")
    st.markdown("#### Fuentes técnicas")
    for d in DEVICES:
        st.markdown(f"- **{d['tag']} – {d['model']}**: {d['source']}")
    st.markdown("- Siemens S7-1200 CPU 1214C: https://docs.tia.siemens.cloud/")
    st.markdown("- Siemens SM 1231 AI: https://docs.tia.siemens.cloud/")
    st.markdown("- Siemens SM 1232 AQ: https://docs.tia.siemens.cloud/")

st.markdown("---")
st.markdown('<div style="text-align:center;color:#7890a2;font-size:11px">SORTLAB · Proyecto académico de Mecatrónica Industrial · Aplicación demostrativa sin conexión a maquinaria real</div>',unsafe_allow_html=True)
