
import streamlit as st
import plotly.express as px

from utils.carrega_dados import carregar_dados

# Configuração da página
st.set_page_config(
    page_title="Análise do Comércio",
    page_icon="🌎",
    layout="wide"
)

# Carregar dados
df = carregar_dados()

# Título
st.title("🌎 Análise do Comércio Internacional")

st.markdown("""
Nesta página, analisamos as exportações e o comércio
internacional dos países ao longo do período estudado.
""")

st.divider()

# Identificar indicadores comerciais
indicadores_comercio = df[
    df["Indicador"].str.contains(
        "export|comércio|trade",
        case=False,
        na=False
    )
]["Indicador"].unique()

if len(indicadores_comercio) == 0:
    st.warning("Não foram encontrados indicadores de comércio.")
    st.stop()

# Filtros
col1, col2 = st.columns(2)

with col1:
    indicador = st.selectbox(
        "Selecione o indicador:",
        options=sorted(indicadores_comercio)
    )

with col2:
    paises = st.multiselect(
        "Selecione os países:",
        options=sorted(df["Pais"].unique()),
        default=sorted(df["Pais"].unique())
    )

# Seleção do ano
anos_disponiveis = sorted(
    df[df["Indicador"] == indicador]["Ano"].dropna().unique()
)

ano = st.select_slider(
    "Selecione o ano:",
    options=[int(a) for a in anos_disponiveis],
    value=int(max(anos_disponiveis))
)

# Filtrar dados
df_comercio = df[
    (df["Indicador"] == indicador) &
    (df["Pais"].isin(paises)) &
    (df["Ano"] == ano)
].copy()

st.divider()

# Gráfico de barras horizontais
st.subheader(f"Comparação entre países — {ano}")

if not df_comercio.empty:

    df_comercio = df_comercio.sort_values(
        by="Valor",
        ascending=True
    )

    grafico = px.bar(
        df_comercio,
        x="Valor",
        y="Pais",
        orientation="h",
        color="Pais",
        title=f"{indicador} por país em {ano}",
        labels={
            "Valor": "Valor do indicador",
            "Pais": "País"
        },
        hover_data={
            "Pais": True,
            "Valor": ":,.2f"
        }
    )

    grafico.update_layout(
        template="plotly_white",
        showlegend=False,
        xaxis_title="Valor",
        yaxis_title="País"
    )

    st.plotly_chart(
        grafico,
        use_container_width=True
    )

else:
    st.warning("Não existem dados para os filtros selecionados.")

st.markdown("""
### 💡 Interpretação dos resultados

Os indicadores de exportações e comércio internacional
permitem observar a participação das economias nas relações
comerciais. A comparação entre os países ajuda a identificar
diferenças de desempenho e mudanças ao longo dos anos.

Os filtros permitem analisar como cada país se comportou
em diferentes períodos, destacando possíveis avanços e oscilações.
""")

# Tabela
st.subheader("Dados utilizados na análise")

st.dataframe(
    df_comercio,
    use_container_width=True,
    hide_index=True
)