
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

# Configuração da página
st.set_page_config(
    page_title="Mercado de Trabalho",
    page_icon="👷",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("👷 Análise do Mercado de Trabalho")

st.markdown("""
Nesta página, analisamos a taxa de desemprego dos países,
observando suas variações ao longo do período estudado.
""")

st.divider()

# Identificar o indicador de desemprego
indicadores_desemprego = df[
    df["Indicador"].str.contains(
        "unemployment|desemprego",
        case=False,
        na=False
    )
]["Indicador"].unique()

if len(indicadores_desemprego) == 0:
    st.warning("Não foi encontrado um indicador de desemprego.")
    st.stop()

# Utilizar automaticamente o indicador de desemprego
indicador = indicadores_desemprego[0]

# Filtros
col1, col2 = st.columns(2)

with col1:
    paises = st.multiselect(
        "Selecione os países:",
        options=sorted(df["Pais"].unique()),
        default=sorted(df["Pais"].unique())
    )

with col2:
    anos = sorted(
        df[df["Indicador"] == indicador]["Ano"].dropna().unique()
    )

periodo = st.slider(
    "Selecione o período:",
    min_value=int(min(anos)),
    max_value=int(max(anos)),
    value=(int(min(anos)), int(max(anos)))
)

# Filtrar dados
df_trabalho = df[
    (df["Indicador"] == indicador) &
    (df["Pais"].isin(paises)) &
    (df["Ano"] >= periodo[0]) &
    (df["Ano"] <= periodo[1])
].copy()

st.divider()


# Gráfico de linhas
st.subheader("Evolução da taxa de desemprego")

if not df_trabalho.empty:

    grafico = px.line(
        df_trabalho,
        x="Ano",
        y="Valor",
        color="Pais",
        markers=True,
        title="Evolução do desemprego por país",
        labels={
            "Ano": "Ano",
            "Valor": "Taxa de desemprego (%)",
            "Pais": "País"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        hovermode="x unified",
        xaxis_title="Ano",
        yaxis_title="Taxa de desemprego (%)",
        legend_title="Países"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
    ### 💡 Interpretação dos resultados

    A taxa de desemprego permite avaliar as condições do mercado
    de trabalho em cada país. A comparação ao longo dos anos
    ajuda a identificar períodos de aumento ou redução do
    desemprego.

    As diferenças entre os países demonstram que as condições
    de emprego variam entre as economias. Os filtros permitem
    observar essas mudanças em diferentes períodos.
    """)