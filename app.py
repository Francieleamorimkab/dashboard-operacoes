import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(page_title="Dashboard | Operações", layout="wide")

dados = {
    "Produto": list(("CDC Lojista", "EP Balcão", "Saque CCK", "Parc. Cartão")),
    "Operacoes_2026": list((137717376.01, 110173900.81, 13771737.60, 13771737.60)),
    "Operacoes_2027": list((148734766.09, 118987812.87, 14873476.61, 14873476.61)),
    "Participacao_2027": list((50, 40, 5, 5)),
}
df = pd.DataFrame(dados)

st.title("📊 DASHBOARD | OPERAÇÕES (2026 vs 2027)")
st.divider()

c1, c2, c3, c4 = st.columns(4)
c1.metric("OPERAÇÕES 2026", "R$ 275,43M")
c2.metric("OPERAÇÕES 2027", "R$ 297,47M", "+8,00%")
c3.metric("CRESCIMENTO (R$)", "+R$ 22,03M")
c4.metric("CRESCIMENTO (%)", "8,00%", "Linear em todos os produtos")

st.divider()

col_esq, col_dir = st.columns(list((1.4, 1)))

with col_esq:
    st.subheader("Comparativo de Operações: 2026 vs 2027")
    df_melted = df.melt(
        id_vars="Produto",
        value_vars=list(("Operacoes_2026", "Operacoes_2027")),
        var_name="Ano",
        value_name="Valor",
    )
    df_melted["Ano"] = df_melted["Ano"].replace(
        {"Operacoes_2026": "2026", "Operacoes_2027": "2027"}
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
        yaxis_visible=False,
        xaxis_title="",
        legend_title="",
    )
    st.plotly_chart(fig_bar, use_container_width=True)

with col_dir:
    st.subheader("Representatividade 2027")
    fig_pie = px.pie(
        df,
        values="Participacao_2027",
        names="Produto",
        hole=0.55,
        color_discrete_sequence=list(("#00cc96", "#3182ce", "#805ad5", "#dd6b20")),
    )
    fig_pie.update_traces(textinfo="percent+label")
    fig_pie.update_layout(
        paper_bgcolor="rgba(0,0,0,0)", showlegend=False
    )
    st.plotly_chart(fig_pie, use_container_width=True)
