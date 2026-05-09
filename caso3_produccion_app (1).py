import streamlit as st
import pandas as pd
import plotly.express as px
import os

st.set_page_config(
    page_title="Production Elite Dashboard - Desarrollado por Juan David Medina Bolaños y Alejandro Jesurun Arévalo",
    page_icon="🏭",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
<style>
    .stApp {
        background:
            radial-gradient(circle at top left, rgba(212,175,55,0.18), transparent 28%),
            radial-gradient(circle at top right, rgba(30,64,175,0.18), transparent 25%),
            linear-gradient(135deg, #050505 0%, #111827 45%, #020617 100%);
        color: #f8fafc;
    }

    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #020617 0%, #111827 50%, #1f2937 100%);
        border-right: 1px solid rgba(212,175,55,0.25);
    }

    .block-container {
        padding-top: 1rem;
        padding-bottom: 2rem;
    }

    h1, h2, h3 {
        color: #f8fafc;
    }

    .hero {
        background:
            linear-gradient(135deg, rgba(17,24,39,0.96), rgba(2,6,23,0.96)),
            radial-gradient(circle at top left, rgba(212,175,55,0.28), transparent 38%);
        padding: 2rem;
        border-radius: 30px;
        border: 1px solid rgba(212,175,55,0.32);
        box-shadow: 0 24px 70px rgba(0,0,0,0.55);
        margin-bottom: 1.4rem;
    }

    .hero-title {
        font-size: 2.7rem;
        font-weight: 900;
        letter-spacing: -1px;
        color: #fefce8;
    }

    .hero-subtitle {
        font-size: 1rem;
        color: #d1d5db;
        margin-top: 0.4rem;
    }

    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, rgba(31,41,55,0.98), rgba(2,6,23,0.98));
        border: 1px solid rgba(212,175,55,0.28);
        border-radius: 22px;
        padding: 0.9rem;
        box-shadow: 0 16px 45px rgba(0,0,0,0.42);
        min-height: 125px;
    }

    div[data-testid="stMetricLabel"] {
        color: #fde68a;
        font-weight: 800;
        font-size: 0.82rem;
        white-space: normal;
    }

    div[data-testid="stMetricValue"] {
        color: #ffffff;
        font-size: 1.28rem;
        font-weight: 900;
        white-space: normal;
        overflow-wrap: anywhere;
    }

    .section-title {
        font-size: 1.35rem;
        font-weight: 900;
        margin: 1.3rem 0 0.8rem 0;
        color: #fde68a;
    }

    .note {
        color: #cbd5e1;
        font-size: 0.9rem;
        margin-top: 1.5rem;
        padding: 1rem;
        border-top: 1px solid rgba(212,175,55,0.25);
    }
</style>
""", unsafe_allow_html=True)


@st.cache_data
def cargar_datos():
    ruta = os.path.join(os.path.dirname(__file__), "caso3_produccion_dataset.csv")
    df = pd.read_csv(ruta)
    df["fecha_produccion"] = pd.to_datetime(df["fecha_produccion"])
    return df


df = cargar_datos()

with st.sidebar:
    st.markdown("## 🏭 Production Elite")
    st.markdown("### Executive Control Panel")
    st.markdown("---")

    linea_sel = st.multiselect(
        "🏭 Línea de producción",
        options=sorted(df["linea_produccion"].unique()),
        default=list(df["linea_produccion"].unique())
    )

    producto_sel = st.multiselect(
        "📦 Producto",
        options=sorted(df["producto"].unique()),
        default=list(df["producto"].unique())
    )

    turno_sel = st.multiselect(
        "🕒 Turno",
        options=sorted(df["turno"].unique()),
        default=list(df["turno"].unique())
    )

    maquina_sel = st.multiselect(
        "⚙️ Máquina",
        options=sorted(df["maquina"].unique()),
        default=list(df["maquina"].unique())
    )

    causa_sel = st.selectbox(
        "🚨 Causa de paro",
        options=["Todas"] + sorted(df["causa_paro"].unique())
    )

    ver_criticos = st.checkbox("🔥 Solo órdenes críticas")

    st.markdown("---")
    st.caption("Producción · Calidad · Costos · Eficiencia")


df_f = df.copy()

df_f = df_f[df_f["linea_produccion"].isin(linea_sel)]
df_f = df_f[df_f["producto"].isin(producto_sel)]
df_f = df_f[df_f["turno"].isin(turno_sel)]
df_f = df_f[df_f["maquina"].isin(maquina_sel)]

if causa_sel != "Todas":
    df_f = df_f[df_f["causa_paro"] == causa_sel]

if ver_criticos:
    df_f = df_f[
        (df_f["eficiencia_pct"] < 75) |
        (df_f["tasa_defectos_pct"] > 5) |
        (df_f["tiempo_paro_min"] > 60)
    ]


st.markdown("""
<div class="hero">
    <div class="hero-title">🏭 Production Elite Dashboard</div>
    <div class="hero-subtitle">
        Centro ejecutivo de control para producción, eficiencia operativa, calidad, costos, energía y paros de máquina.
    </div>
</div>
""", unsafe_allow_html=True)


total_ordenes = len(df_f)
unidades_prod = df_f["unidades_producidas"].sum()
eficiencia_prom = df_f["eficiencia_pct"].mean() if total_ordenes > 0 else 0
defectos_prom = df_f["tasa_defectos_pct"].mean() if total_ordenes > 0 else 0
costo_total = df_f["costo_produccion_cop"].sum()
paro_prom = df_f["tiempo_paro_min"].mean() if total_ordenes > 0 else 0

k1, k2, k3, k4, k5, k6 = st.columns(6)

k1.metric("📋 Órdenes", f"{total_ordenes:,}")
k2.metric("📦 Unidades", f"{unidades_prod:,.0f}")
k3.metric("⚡ Eficiencia", f"{eficiencia_prom:.1f}%")
k4.metric("🧪 Defectos", f"{defectos_prom:.2f}%")
k5.metric("💰 Costo Total", f"${costo_total/1_000_000:.1f} M")
k6.metric("⏱️ Paro Prom.", f"{paro_prom:.1f} min")


st.markdown('<div class="section-title">📈 Pulso operativo de producción</div>', unsafe_allow_html=True)

col1, col2 = st.columns([1.45, 1])

with col1:
    produccion_mes = (
        df_f.groupby(df_f["fecha_produccion"].dt.to_period("M"))
        .agg(
            unidades=("unidades_producidas", "sum"),
            eficiencia=("eficiencia_pct", "mean")
        )
        .reset_index()
    )
    produccion_mes["fecha_produccion"] = produccion_mes["fecha_produccion"].astype(str)

    fig1 = px.area(
        produccion_mes,
        x="fecha_produccion",
        y="unidades",
        title="📅 Producción mensual",
        markers=True,
        labels={"fecha_produccion": "Mes", "unidades": "Unidades producidas"},
        color_discrete_sequence=["#d4af37"]
    )
    fig1.update_layout(
        template="plotly_dark",
        height=390,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig1, use_container_width=True)

with col2:
    unidades_linea = (
        df_f.groupby("linea_produccion")["unidades_producidas"]
        .sum()
        .reset_index()
        .sort_values("unidades_producidas", ascending=False)
    )

    fig2 = px.pie(
        unidades_linea,
        names="linea_produccion",
        values="unidades_producidas",
        hole=0.55,
        title="🏭 Participación por línea",
        color_discrete_sequence=px.colors.sequential.Aggrnyl
    )
    fig2.update_layout(
        template="plotly_dark",
        height=390,
        paper_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig2, use_container_width=True)


col3, col4 = st.columns([1, 1.45])

with col3:
    eficiencia_linea = (
        df_f.groupby("linea_produccion")
        .agg(eficiencia=("eficiencia_pct", "mean"))
        .reset_index()
        .sort_values("eficiencia", ascending=True)
    )

    fig3 = px.bar(
        eficiencia_linea,
        x="eficiencia",
        y="linea_produccion",
        orientation="h",
        title="⚡ Eficiencia promedio por línea",
        labels={"eficiencia": "Eficiencia %", "linea_produccion": ""},
        color="eficiencia",
        color_continuous_scale="Aggrnyl",
        text_auto=".1f"
    )
    fig3.update_layout(
        template="plotly_dark",
        height=390,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )
    st.plotly_chart(fig3, use_container_width=True)

with col4:
    top_productos = (
        df_f.groupby("producto")
        .agg(
            unidades=("unidades_producidas", "sum"),
            costo=("costo_produccion_cop", "sum"),
            defectos=("unidades_defectuosas", "sum")
        )
        .reset_index()
        .sort_values("unidades", ascending=False)
    )

    fig4 = px.bar(
        top_productos,
        x="producto",
        y="unidades",
        title="🏆 Producción por producto",
        labels={"producto": "Producto", "unidades": "Unidades producidas"},
        color="unidades",
        color_continuous_scale="Cividis",
        text_auto=".2s"
    )
    fig4.update_layout(
        template="plotly_dark",
        height=390,
        xaxis_tickangle=-30,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )
    st.plotly_chart(fig4, use_container_width=True)


st.markdown('<div class="section-title">🧠 Calidad, energía y costo</div>', unsafe_allow_html=True)

col5, col6 = st.columns([1.35, 1])

with col5:
    fig5 = px.scatter(
        df_f,
        x="consumo_energia_kwh",
        y="costo_produccion_cop",
        size="unidades_producidas",
        color="linea_produccion",
        hover_data=["producto", "maquina", "turno", "eficiencia_pct"],
        title="💎 Energía vs costo de producción",
        labels={
            "consumo_energia_kwh": "Consumo de energía kWh",
            "costo_produccion_cop": "Costo de producción COP"
        },
        color_discrete_sequence=px.colors.qualitative.Set2
    )
    fig5.update_layout(
        template="plotly_dark",
        height=430,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)"
    )
    st.plotly_chart(fig5, use_container_width=True)

with col6:
    defectos_maquina = (
        df_f.groupby("maquina")
        .agg(
            defectos_pct=("tasa_defectos_pct", "mean"),
            paro=("tiempo_paro_min", "mean")
        )
        .reset_index()
        .sort_values("defectos_pct", ascending=False)
    )

    fig6 = px.bar(
        defectos_maquina,
        x="maquina",
        y="defectos_pct",
        title="🧪 Tasa de defectos por máquina",
        labels={"maquina": "Máquina", "defectos_pct": "Defectos %"},
        color="defectos_pct",
        color_continuous_scale="OrRd",
        text_auto=".2f"
    )
    fig6.update_layout(
        template="plotly_dark",
        height=430,
        xaxis_tickangle=-35,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        showlegend=False
    )
    st.plotly_chart(fig6, use_container_width=True)


st.markdown('<div class="section-title">🌡️ Mapa de calor operativo</div>', unsafe_allow_html=True)

pivot = df_f.pivot_table(
    values="eficiencia_pct",
    index="linea_produccion",
    columns="turno",
    aggfunc="mean"
).round(1)

fig7 = px.imshow(
    pivot,
    title="Eficiencia promedio por línea y turno",
    color_continuous_scale="Aggrnyl",
    text_auto=True
)
fig7.update_layout(
    template="plotly_dark",
    height=380,
    paper_bgcolor="rgba(0,0,0,0)"
)
st.plotly_chart(fig7, use_container_width=True)


st.markdown('<div class="section-title">🚨 Órdenes críticas</div>', unsafe_allow_html=True)

criticos = df_f[
    (df_f["eficiencia_pct"] < 75) |
    (df_f["tasa_defectos_pct"] > 5) |
    (df_f["tiempo_paro_min"] > 60)
][[
    "id_orden",
    "fecha_produccion",
    "linea_produccion",
    "producto",
    "turno",
    "maquina",
    "unidades_producidas",
    "eficiencia_pct",
    "tasa_defectos_pct",
    "tiempo_paro_min",
    "causa_paro"
]].sort_values(["eficiencia_pct", "tasa_defectos_pct"], ascending=[True, False])

if len(criticos) > 0:
    st.dataframe(criticos, use_container_width=True)
else:
    st.success("✅ No hay órdenes críticas con los filtros actuales.")


with st.expander("📋 Ver base filtrada completa"):
    st.dataframe(df_f, use_container_width=True)

    st.download_button(
        "⬇️ Descargar CSV filtrado",
        df_f.to_csv(index=False),
        "produccion_filtrado.csv",
        mime="text/csv"
    )

st.markdown("""
<div class="note">
🔧 Dashboard desarrollado con Streamlit + Plotly · Caso 3 Producción Elite<br>
Diseñado por Juan David Medina y Alejandro Jesurun
</div>
""", unsafe_allow_html=True)