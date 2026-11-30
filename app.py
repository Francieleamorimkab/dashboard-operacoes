import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configuração da página
st.set_page_config(page_title="Dashboard | Operações", layout="wide")

# 2. Paleta corporativa exata do seu Excel
st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp { background-color: #f8fafc; color: #1e293b; }
    .banner-titulo {
        background-color: #d9e2ec;
        color: #102a43;
        padding: 14px;
        border-radius: 6px;
        text-align: center;
        font-size: 24px;
        font-weight: 700;
        margin-bottom: 20px;
        letter-spacing: 0.5px;
    }
    .kpi-card {
        padding: 18px 20px;
        border-radius: 6px;
        color: #ffffff;
        box-shadow: 0 2px 4px rgba(0,0,0,0.08);
    }
    .kpi-label {
        font-size: 12px;
        font-weight: 700;
        text-transform: uppercase;
        opacity: 0.9;
        margin-bottom: 6px;
    }
    .kpi-value {
        font-size: 22px;
        font-weight: 700;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# 3. Base de Dados
dados = {
    "Produto": list(("CDC LOJISTA", "EP BALCÃO", "SAQUE CCK", "PARC. CARTÃO")),
    "Operações 2026 (R$)": list((137717376.01, 110173900.81, 13771737.60, 13771737.60)),
    "Operações 2027 (R$)": list((148734766.09, 118987812.87, 14873476.61, 14873476.61)),
    "Participação 2027 (%)": list((50, 40, 5, 5)),
}
df = pd.DataFrame(dados)

# 4. Faixa de Título
st.markdown('<div class="banner-titulo">DASHBOARD | OPERAÇÕES</div>', unsafe_allow_html=True)

# 5. Cartões de Indicadores
c1, c2, c3, c4 = st.columns(4)

with c1:
    st.markdown(
        """
        <div class="kpi-card" style="background-color: #1b365d;">
            <div class="kpi-label">OPERAÇÕES 2026</div>
            <div class="kpi-value">R$ 275.434.752,02</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
        <div class="kpi-card" style="background-color: #2c6e91;">
            <div class="kpi-label">OPERAÇÕES 2027</div>
            <div class="kpi-value">R$ 297.469.532,18</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        """
        <div class="kpi-card" style="background-color: #627d98;">
            <div class="kpi-label">CRESCIMENTO (R$)</div>
            <div class="kpi-value">R$ 22.034.780,16</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

with c4:
    st.markdown(
        """
        <div class="kpi-card" style="background-color: #9aa5b1;">
            <div class="kpi-label">CRESCIMENTO (%)</div>
            <div class="kpi-value">8,00%</div>
        </div>
    """,
        unsafe_allow_html=True,
    )

st.write("")
st.divider()

# 6. Gráficos Lado a Lado
col_esq, col_dir = st.columns(list((1.35, 1)))

with col_esq:
    st.subheader("COMPARATIVO DE OPERAÇÕES - 2026 X 2027")
    df_melted = df.melt(
        id_vars="Produto",
        value_vars=list(("Operações 2026 (R$)", "Operações 2027 (R$)")),
        var_name="Ano",
        value_name="Valor",
    )
    df_melted["Ano"] = df_melted["Ano"].replace(
        {"Operações 2026 (R$)": "2026", "Operações 2027 (R$)": "2027"}
    )

    fig_bar = px.bar(
        df_melted,
        x="Produto",
        y="Valor",
        color="Ano",
        barmode="group",
        color_discrete_map={"2026": "#3b66bc", "2027": "#9eb0c2"},
        text_auto=".3s",
    )
    fig_bar.update_layout(
        paper_bgcolor="#ffffff",
        plot_bgcolor="#ffffff",
        font_color="#1e293b",
        yaxis_visible=False,
        xaxis_title="",
        legend_title="",
        margin=dict(t=20, b=20, l=20, r=20),
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_dir:
    st.subheader("REPRESENTATIVIDADE 2027")
    fig_pie = px.pie(
        df,
        values="Participação 2027 (%)",
        names="Produto",
        hole=0.45,
        color_discrete_sequence=list(("#4e84c4", "#3b66bc", "#1b365d", "#9eb0c2")),
    )
    fig_pie.update_traces(textinfo="percent+label")
    fig_pie.update_layout(
        paper_bgcolor="#ffffff",
        font_color="#1e293b",
        showlegend=False,
        margin=dict(t=20, b=20, l=20, r=20),
    )
    st.plotly_chart(fig_pie, use_container_width=True)

st.divider()

# 7. Tabela Detalhada (Formatada em Real Brasileiro)
st.subheader("DETALHAMENTO POR PRODUTO")

df_tabela = df.copy()
for col in list(("Operações 2026 (R$)", "Operações 2027 (R$)")):
    df_tabela[col] = df_tabela[col].apply(
        lambda x: f"R$ {x:,.2f}".replace(",", "X")
        .replace(".", ",")
        .replace("X", ".")
    )

df_tabela["Participação 2027 (%)"] = df_tabela["Participação 2027 (%)"].apply(
    lambda x: f"{x}%"
)

st.dataframe(df_tabela, use_container_width=True, hide_index=True)
