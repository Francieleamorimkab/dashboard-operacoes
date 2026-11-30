import pandas as pd
import plotly.express as px
import streamlit as st

# 1. Configuração da página
st.set_page_config(page_title="Dashboard | Operações", layout="wide")

# 2. Esconde menus em inglês do sistema e aplica visual escuro executivo
st.markdown(
    """
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp { background-color: #161d24; color: #ffffff; }
    div[data-testid="metric-container"] {
        background-color: #212b36;
        border: 1px solid #32404e;
        padding: 15px;
        border-radius: 10px;
    }
    </style>
""",
    unsafe_allow_html=True,
)

# 3. Base de Dados (Para atualizar no futuro, altere apenas os números abaixo)
dados = {
    "Produto": list(("CDC Lojista", "EP Balcão", "Saque CCK", "Parc. Cartão")),
    "Operações 2026 (R$)": list((137717376.01, 110173900.81, 13771737.60, 13771737.60)),
    "Operações 2027 (R$)": list((148734766.09, 118987812.87, 14873476.61, 14873476.61)),
    "Participação 2027 (%)": list((50, 40, 5, 5)),
}
df = pd.DataFrame(dados)

# 4. Título Principal
st.title("📊 DASHBOARD | OPERAÇÕES (2026 vs 2027)")
st.divider()

# 5. Cartões de Indicadores (Topo)
c1, c2, c3, c4 = st.columns(4)
c1.metric("OPERAÇÕES 2026", "R$ 275,43M")
c2.metric("OPERAÇÕES 2027", "R$ 297,47M", "+8,00%")
c3.metric("CRESCIMENTO (R$)", "+R$ 22,03M")
c4.metric("CRESCIMENTO (%)", "8,00%", "Linear em todos os produtos")

st.divider()

# 6. Gráficos Lado a Lado (Meio)
col_esq, col_dir = st.columns(list((1.4, 1)))

with col_esq:
    st.subheader("Comparativo de Operações: 2026 vs 2027")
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
        color_discrete_map={"2026": "#4a5568", "2027": "#00cc96"},
        text_auto=".3s",
    )
    fig_bar.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        yaxis_visible=False,
        xaxis_title="",
        legend_title="",
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_dir:
    st.subheader("Representatividade 2027")
    fig_pie = px.pie(
        df,
        values="Participação 2027 (%)",
        names="Produto",
        hole=0.55,
        color_discrete_sequence=list(("#00cc96", "#3182ce", "#805ad5", "#dd6b20")),
    )
    fig_pie.update_traces(textinfo="percent+label")
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        font_color="white",
        showlegend=False,
    )
    st.plotly_chart(fig_pie, use_container_width=True)

st.divider()

# 7. Tabela Detalhada (Base)
st.subheader("Detalhamento Consolidado por Produto")
st.dataframe(df, use_container_width=True, hide_index=True)
