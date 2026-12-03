
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

# Configuração da página
st.set_page_config(
    page_title="Visão Geral",
    page_icon="🔎",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("🔎 Visão Geral dos Indicadores Econômicos")

st.markdown("""
Explore os indicadores econômicos dos países selecionados
e acompanhe sua evolução ao longo dos anos.
""")

st.divider()

# Filtros
col1, col2 = st.columns(2)

with col1:
    paises = st.multiselect(
        "Selecione os países:",
        options=sorted(df["Pais"].unique()),
        default=sorted(df["Pais"].unique())
    )

with col2:
    indicadores = st.selectbox(
        "Selecione o indicador:",
        options=sorted(df["Indicador"].unique())
    )

# Filtrar dados
df_filtrado = df[
    (df["Pais"].isin(paises)) &
    (df["Indicador"] == indicadores)
]

st.divider()

# Gráfico
st.subheader(f"Evolução de {indicadores}")

if not df_filtrado.empty:

    grafico = px.line(
        df_filtrado,
        x="Ano",
        y="Valor",
        color="Pais",
        markers=True,
        title=f"{indicadores} por país ao longo dos anos",
        labels={
            "Ano": "Ano",
            "Valor": "Valor",
            "Pais": "País"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        hovermode="x unified"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
### 💡 Interpretação dos resultados

O gráfico permite observar como os indicadores econômicos
evoluíram entre 2000 e 2024. A comparação entre os países
possibilita identificar diferenças de comportamento, períodos
de crescimento ou queda e possíveis oscilações ao longo do tempo.

A interpretação varia conforme o indicador e os países
selecionados nos filtros.
""")

# Tabela
st.subheader("Dados utilizados na análise")

st.dataframe(
    df_filtrado,
    use_container_width=True,
    hide_index=True
)